# Customer Review Sentiment Analyzer

**Assignment ID:** AI-03  
**Duration:** 3 Hours  
**Tech Stack:** Python · Streamlit · Pandas · Groq API

## 1. Project Goal
The Customer Review Sentiment Analyzer analyzes customer product reviews and classifies each review as Positive, Neutral, or Negative. It extracts product aspects and summarizes recurring complaints to help businesses understand customer satisfaction.

**Input:** `product_reviews.csv`  
**Output:** Sentiment, reason, aspects, rating comparison, charts, top complaints, and downloadable analyzed CSV.

## 2. Dataset Design
The sample dataset contains 120 synthetic review records. Required columns:

| Column | Description |
|---|---|
| `review_id` | Unique review ID |
| `product` | Product name |
| `rating` | Star rating from 1–5 |
| `review_text` | Customer review |
| `review_date` | Date (YYYY-MM-DD) |

## 3. System Architecture and Data Flow
1. User uploads a CSV in Streamlit.
2. Pandas validates columns, row count, ratings, and review text.
3. Pandas calculates rating distribution and review counts.
4. Customer names, emails, and phone-like numbers are redacted before AI submission.
5. Groq AI classifies reviews and extracts aspects.
6. Python validates the JSON and allowed sentiment labels.
7. Pandas compares AI sentiment with rating-derived sentiment.
8. Streamlit displays results, charts, and downloadable CSV.

## 4. AI Model and API Details
The app calls the Groq API using the Groq Python SDK. The default model is `llama-3.3-70b-versatile`; change it in the sidebar if your Groq account uses another available model. The API key is read from `.env` or Streamlit Secrets.

## 5. Python vs AI Responsibilities
**Python/Pandas:** CSV validation, row counts, rating averages, rating distribution, product counts, filtering, mismatch calculation, and CSV export.  
**Groq AI:** sentiment classification, concise explanation, aspect extraction, and complaint summarization.

## 6. AI JSON Format
Each review must return:
```json
{"sentiment":"Positive","reason":"The customer liked the camera.","aspects":["quality"]}
```
Allowed sentiment values are exactly `Positive`, `Neutral`, and `Negative`. Invalid labels or malformed JSON are rejected and retried; they are not silently corrected.

## 7. Error Handling
The app reports empty files, missing columns, fewer than 100 rows, invalid ratings, empty review text, missing API keys, API failures, and invalid AI output. A review that still fails after retries is marked `Analysis Error` for review.

## 8. Security and Privacy
- Store the API key in `.env` or Streamlit Secrets.
- Never commit `.env`.
- `.gitignore` excludes secrets and generated cache files.
- Customer names, emails, and phone-like numbers are redacted before API submission.
- Use synthetic or approved, non-confidential data.

## 9. Design Choices and Trade-offs
- Streamlit provides a quick interactive interface.
- Pandas handles deterministic calculations.
- Groq handles language understanding.
- JSON provides structured AI output.
- Bar charts compare rating and sentiment distributions.

## 10. Architecture Diagram
```mermaid
flowchart TD
 A[Customer Reviews CSV] --> B[Streamlit Upload]
 B --> C[Pandas Validation]
 C --> D[Data Cleaning and Redaction]
 D --> E[Groq AI]
 E --> F[Sentiment and Aspect JSON]
 F --> G[JSON Validation]
 G --> H[Pandas Rating Comparison]
 H --> I[Dashboard and Charts]
 I --> J[CSV Download]
```

## 11. Build Order and Estimated Time
| Step | Task | Time |
|---|---|---:|
| 1 | Create project files | 10 min |
| 2 | Prepare CSV | 15 min |
| 3 | Build Streamlit UI | 20 min |
| 4 | Pandas validation | 20 min |
| 5 | Connect Groq | 25 min |
| 6 | Sentiment and aspect analysis | 45 min |
| 7 | Complaint summary and charts | 30 min |
| 8 | Testing and fixes | 15 min |
| **Total** | | **180 min** |

## 12. Folder Structure
```text
customer_review_sentiment_analyzer/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── data/
│   └── product_reviews.csv
├── prompts/
│   ├── sentiment_prompt.txt
│   ├── aspect_prompt.txt
│   └── complaint_prompt.txt
├── results/
└── test-log.md
```

## 13. Run Locally
1. Install Python 3.10 or later.
2. Extract the ZIP and open the project folder in VS Code.
3. Create and activate a virtual environment.
4. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
5. Copy `.env.example` to `.env` and add your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   GROQ_MODEL=llama-3.3-70b-versatile
   ```
6. Run:
   ```bash
   streamlit run app.py
   ```
7. Upload `data/product_reviews.csv` to test the app.

## 14. GitHub and Deployment
1. Create a GitHub repository.
2. Upload the project files, excluding `.env`.
3. Connect the repository to Streamlit Community Cloud.
4. Select `app.py` as the entry point.
5. Add `GROQ_API_KEY` (and optionally `GROQ_MODEL`) in Streamlit App Secrets.
6. Deploy and test with the sample CSV.

## 15. Testing and Improvement
Run at least 10 test inputs. Include positive, negative, neutral, sarcastic, mixed, and Hinglish reviews, plus invalid CSV and API/JSON failure cases. Record actual Pass/Fail results in `test-log.md`. Make one prompt change, rerun the same cases, and honestly report whether it helped.

## 16. Responsible AI and Evaluation
- Do not submit confidential customer information.
- Redact obvious personal identifiers before API calls.
- Explain rating/sentiment mismatches rather than hiding them.
- Review AI output before making business decisions.
- Evaluate label validity, aspect extraction, complaint usefulness, and rating agreement.

**Important:** The sample reviews are synthetic. Replace them only with data you are authorized to process.
