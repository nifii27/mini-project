import os
import re
import json
import time
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
st.set_page_config(page_title="Customer Review Sentiment Analyzer", page_icon="🛍️", layout="wide")

REQUIRED_COLUMNS = ["review_id", "product", "rating", "review_text", "review_date"]
ALLOWED_SENTIMENTS = {"Positive", "Neutral", "Negative"}
DEFAULT_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

def get_api_key():
    try:
        return st.secrets.get("GROQ_API_KEY", os.getenv("GROQ_API_KEY", ""))
    except Exception:
        return os.getenv("GROQ_API_KEY", "")

def anonymize_text(text):
    text = str(text)
    text = re.sub(r'[\w\.-]+@[\w\.-]+\.\w+', '[EMAIL]', text)
    text = re.sub(r'(?i)\b(?:mr|mrs|ms|dr)\.?\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?', '[NAME]', text)
    text = re.sub(r'\b\d{10}\b', '[PHONE]', text)
    return text

def extract_json(content):
    content = content.strip()
    if content.startswith("```"):
        content = re.sub(r"^```(?:json)?\s*|\s*```$", "", content, flags=re.I)
    start, end = content.find("{"), content.rfind("}")
    if start < 0 or end < start:
        raise ValueError("No JSON object found")
    return json.loads(content[start:end + 1])

def groq_json(client, prompt, retries=2):
    last_error = None
    for attempt in range(retries + 1):
        try:
            response = client.chat.completions.create(
                model=DEFAULT_MODEL,
                messages=[
                    {"role": "system", "content": "Return only valid JSON. Follow the requested schema exactly."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1,
                response_format={"type": "json_object"},
            )
            return extract_json(response.choices[0].message.content or "")
        except Exception as exc:
            last_error = exc
            if attempt < retries:
                time.sleep(1)
    raise RuntimeError(str(last_error))

def analyze_review(client, review):
    safe_text = anonymize_text(review["review_text"])
    prompt = f"""
Analyze this product review. Return exactly one JSON object with:
{{"sentiment":"Positive|Neutral|Negative","reason":"one concise sentence","aspects":["price","quality","delivery","packaging","service"]}}
Use only these aspect values: price, quality, delivery, packaging, service. Include only aspects actually mentioned.
Review: {safe_text}
"""
    data = groq_json(client, prompt)
    sentiment = data.get("sentiment")
    if sentiment not in ALLOWED_SENTIMENTS:
        raise ValueError(f"Invalid sentiment label: {sentiment!r}")
    if not isinstance(data.get("reason"), str) or not data["reason"].strip():
        raise ValueError("Missing reason")
    aspects = data.get("aspects")
    if not isinstance(aspects, list) or any(a not in {"price", "quality", "delivery", "packaging", "service"} for a in aspects):
        raise ValueError("Invalid aspects list")
    return {"sentiment": sentiment, "reason": data["reason"].strip(), "aspects": aspects}

def validate_dataframe(df):
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        return f"Missing required columns: {', '.join(missing)}"
    if df.empty:
        return "The uploaded CSV is empty."
    if len(df) < 100:
        return f"At least 100 review records are required. Found {len(df)}."
    ratings = pd.to_numeric(df["rating"], errors="coerce")
    if ratings.isna().any() or not ratings.between(1, 5).all():
        return "Ratings must be numeric values from 1 to 5."
    if df["review_text"].fillna("").astype(str).str.strip().eq("").any():
        return "Review text cannot be empty."
    return None

st.title("🛍️ Customer Review Sentiment Analyzer")
st.caption("Upload product reviews to classify sentiment, identify product aspects, and summarize complaints.")

with st.sidebar:
    st.header("Settings")
    model = st.text_input("Groq model", value=DEFAULT_MODEL, help="Must be a model available to your Groq account.")
    if model.strip():
        DEFAULT_MODEL = model.strip()
    st.caption("API key is read from GROQ_API_KEY in Streamlit Secrets or .env.")

uploaded = st.file_uploader("Upload product_reviews.csv", type=["csv"])
if uploaded is None:
    st.info("Upload a CSV with at least 100 rows and these columns: " + ", ".join(REQUIRED_COLUMNS))
    sample_path = Path("data/product_reviews.csv")
    if sample_path.exists():
        st.download_button("Download sample CSV", sample_path.read_bytes(), "product_reviews.csv", "text/csv")
    st.stop()

try:
    df = pd.read_csv(uploaded)
except Exception as exc:
    st.error(f"Could not read CSV: {exc}")
    st.stop()

error = validate_dataframe(df)
if error:
    st.error(error)
    st.stop()

df["rating"] = pd.to_numeric(df["rating"]).astype(int)
df["review_date"] = pd.to_datetime(df["review_date"], errors="coerce")
st.subheader("Dataset preview")
st.dataframe(df.head(10), use_container_width=True)
c1, c2, c3 = st.columns(3)
c1.metric("Total reviews", f"{len(df):,}")
c2.metric("Products", f"{df['product'].nunique():,}")
c3.metric("Average rating", f"{df['rating'].mean():.2f} / 5")

left, right = st.columns(2)
with left:
    st.subheader("Rating distribution")
    rating_counts = df["rating"].value_counts().sort_index()
    st.bar_chart(rating_counts)
with right:
    st.subheader("Reviews per product")
    product_counts = df["product"].value_counts()
    st.bar_chart(product_counts)

if "analysis_results" not in st.session_state:
    st.session_state.analysis_results = None

if st.button("Analyze all reviews with Groq AI", type="primary"):
    api_key = get_api_key()
    if not api_key:
        st.error("Missing GROQ_API_KEY. Add it to your .env file or Streamlit App Secrets.")
        st.stop()
    client = Groq(api_key=api_key)
    results = []
    progress = st.progress(0)
    status = st.empty()
    for idx, row in df.iterrows():
        status.write(f"Analyzing review {idx + 1} of {len(df)}…")
        try:
            result = analyze_review(client, row)
            results.append(result)
        except Exception as exc:
            results.append({"sentiment": "Analysis Error", "reason": str(exc), "aspects": []})
        progress.progress((idx + 1) / len(df))
    analyzed = df.copy()
    analyzed["sentiment"] = [r["sentiment"] for r in results]
    analyzed["reason"] = [r["reason"] for r in results]
    analyzed["aspects"] = [json.dumps(r["aspects"], ensure_ascii=False) for r in results]
    analyzed["rating_sentiment"] = analyzed["rating"].map(
        lambda x: "Positive" if x >= 4 else ("Negative" if x <= 2 else "Neutral")
    )
    analyzed["rating_mismatch"] = (
        analyzed["sentiment"].isin(ALLOWED_SENTIMENTS) &
        (analyzed["sentiment"] != analyzed["rating_sentiment"])
    )
    st.session_state.analysis_results = analyzed
    status.success("Analysis completed. Review any rows marked Analysis Error.")

results = st.session_state.analysis_results
if results is not None:
    st.divider()
    st.subheader("AI analysis results")
    st.dataframe(results, use_container_width=True)
    valid = results[results["sentiment"].isin(ALLOWED_SENTIMENTS)]
    if not valid.empty:
        st.subheader("Sentiment distribution")
        st.bar_chart(valid["sentiment"].value_counts())
        aspect_rows = []
        for _, row in valid.iterrows():
            try:
                for aspect in json.loads(row["aspects"]):
                    aspect_rows.append({"aspect": aspect, "sentiment": row["sentiment"]})
            except Exception:
                pass
        if aspect_rows:
            aspect_df = pd.DataFrame(aspect_rows)
            aspect_pivot = pd.crosstab(aspect_df["aspect"], aspect_df["sentiment"])
            st.subheader("Aspect-wise sentiment")
            st.bar_chart(aspect_pivot)
    mismatch_count = int(results["rating_mismatch"].sum())
    st.metric("AI sentiment / star-rating mismatches", mismatch_count)
    st.download_button(
        "Download analyzed results CSV",
        results.to_csv(index=False).encode("utf-8"),
        "analyzed_reviews.csv",
        "text/csv"
    )

    st.subheader("Top 3 complaints by product")
    products = sorted(results["product"].dropna().astype(str).unique().tolist())
    selected_product = st.selectbox("Select a product", products)
    if st.button("Summarize complaints"):
        api_key = get_api_key()
        if not api_key:
            st.error("Missing GROQ_API_KEY.")
        else:
            client = Groq(api_key=api_key)
            subset = results[(results["product"].astype(str) == selected_product) &
                             (results["sentiment"] == "Negative")]
            review_lines = [
                anonymize_text(str(x))[:500] for x in subset["review_text"].head(40).tolist()
            ]
            if not review_lines:
                st.info("No negative reviews are available for this product.")
            else:
                prompt = (
                    "Summarize the top 3 recurring complaints from these negative product reviews. "
                    'Return JSON only: {"complaints":["complaint 1","complaint 2","complaint 3"]}. '
                    "Do not invent complaints.\nReviews:\n" + "\n".join(f"- {x}" for x in review_lines)
                )
                try:
                    summary = groq_json(client, prompt)
                    complaints = summary.get("complaints")
                    if not isinstance(complaints, list) or not all(isinstance(x, str) for x in complaints):
                        raise ValueError("Invalid complaints JSON")
                    for i, complaint in enumerate(complaints[:3], 1):
                        st.write(f"{i}. {complaint}")
                except Exception as exc:
                    st.error(f"Could not generate complaint summary: {exc}")
