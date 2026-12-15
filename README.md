# Customer Review Sentiment Analyzer

## 1. Project Goal

The **Customer Review Sentiment Analyzer** is a Generative AI application that analyzes customer reviews and generates meaningful sentiment summaries to help businesses understand customer satisfaction.

**Users:** Business teams, product managers, and customer support teams.

**Input:** Customer product reviews CSV file.

**Output:**
- Sentiment classification (Positive, Neutral, Negative).
- Sentiment reason for each review.
- Product aspect extraction.
- Top 3 complaints for a selected product.
- Rating distribution.
- Review counts per product.
- Aspect-wise sentiment analysis chart.
- Downloadable CSV containing analysis results.

**Mandatory Rules Checklist**

- Accept customer review CSV uploads.
- Validate required columns.
- Require at least 100 review records.
- Calculate rating statistics using Pandas.
- Use Groq API for AI analysis.
- Classify reviews into exactly three sentiment labels.
- Extract product aspects as a JSON list.
- Generate the top 3 complaints for a selected product.
- Validate AI-generated JSON responses.
- Compare AI sentiment with star ratings.
- Provide CSV download of analyzed results.

## 2. Dataset Design

**Dataset Source:** Synthetic dataset generated for this project or a public dataset such as Kaggle.

**Dataset Size:** Minimum 100 rows.

**File Name:** `product_reviews.csv`

**Columns:**

| Column | Description |
|---|---|
| review_id | Unique review ID |
| product | Product name |
| rating | Star rating (1–5) |
| review_text | Customer review |
| review_date | Date (YYYY-MM-DD) |

**Products Included:**
- Mobile Phones
- Laptops
- Headphones
- Smart Watches
- Accessories

https://github.com/user-attachments/assets/0acbfbfb-e177-4966-9500-b94953f7d550














## 3. System Architecture and Data Flow

The application follows a simple architecture using Streamlit, Python, Pandas, and Groq AI.

**Data Flow:**

1. Customer reviews CSV is uploaded.
2. Streamlit frontend receives the file.
3. Pandas validates the dataset.
4. Pandas calculates rating distribution and product review counts.
5. Customer names and email addresses are removed from review text.
6. Groq AI analyzes individual customer reviews.
7. AI classifies sentiment and extracts product aspects.
8. Python validates the AI-generated JSON response.
9. Pandas compares sentiment with star ratings.
10. Streamlit displays charts, summaries, and results.
11. User downloads the analyzed CSV file.







<img width="1536" height="1024" alt="Customer Review Sentiment Analyzer Architecture (1)" src="https://github.com/user-attachments/assets/52802fd8-2c0f-4cbc-9002-df9f6220a59d" />


## 4. AI Model and API Details

**Generative AI:** Groq API

**AI Model:** OpenAI-compatible model available through Groq (configure the selected Groq model in the application).

**AI Tasks:**
- Customer review sentiment classification.
- Sentiment explanation.
- Product aspect extraction.
- Complaint identification.
- Product-wise complaint summarization.

**API Integration:**
- Use Groq Python SDK.
- Read the API key from `.env` or Streamlit Secrets.
- Send only the required review information to the AI model.
- Receive structured JSON responses.
- Validate the response before displaying results.

## 5. Python vs AI Responsibilities

| Python / Pandas | Groq AI |
|---|---|
| Validate CSV | Classify sentiment |
| Check required columns | Explain sentiment |
| Count reviews | Extract product aspects |
| Calculate average ratings | Identify complaints |
| Calculate rating distribution | Summarize top 3 complaints |
| Compare ratings and sentiment | Understand customer feedback |
| Filter product reviews | Generate natural-language summaries |
| Generate CSV download | Return structured JSON |

## 6. Data Structures

The main dataset is stored in a Pandas DataFrame.

**PYTHON:**

```python
{
    "review_id": 1,
    "product": "Mobile Phone",
    "rating": 4,
    "review_text": "The camera quality is excellent.",
    "review_date": "2026-12-01"
}
```

**AI JSON RESPONSE:**

```json
{
    "sentiment": "Positive",
    "reason": "The customer appreciates the camera quality.",
    "aspects": ["quality"]
}
```

**Allowed Sentiment Values:**
- Positive
- Neutral
- Negative

## 7. Error Handling

| Error | Handling |
|---|---|
| Empty CSV | Display an error message |
| Missing columns | Show missing column names |
| Less than 100 rows | Display minimum row requirement |
| Invalid ratings | Reject ratings outside 1–5 |
| Empty review text | Skip or reject empty reviews |
| Groq API failure | Display API error and allow retry |
| Invalid JSON | Reject and request a new AI response |
| Invalid sentiment label | Reject and request a new AI response |
| No product selected | Display a selection message |
| Empty AI results | Display a suitable warning |
| CSV download failure | Display an error message |

## 8. Security and Privacy

- Store API keys in `.env`.
- Never upload `.env` to GitHub.
- Add `.env` to `.gitignore`.
- Never hardcode API keys in Python files.
- Remove customer names before sending reviews to Groq.
- Remove customer email addresses before AI analysis.
- Do not upload real confidential customer information.
- Send only necessary review data to the AI model.
- Avoid exposing sensitive customer information in results.

## 9. Customized Design Choices and Trade-offs

| Design Choice | Alternative | Recommendation |
|---|---|---|
| CSV Upload | Database | CSV for a small project |
| Streamlit | Flask | Streamlit for quick development |
| Groq API | Local AI Model | Groq API for AI analysis |
| Pandas | Manual calculations | Pandas for accuracy |
| JSON Output | Plain Text | JSON for structured responses |
| Bar Chart | Pie Chart | Bar chart for aspect comparison |
| CSV Download | Database Export | CSV for easy sharing |

**Technology Stack:**

- Frontend: Streamlit
- Programming Language: Python
- Data Processing: Pandas
- Generative AI: Groq API
- Visualization: Streamlit Charts
- Environment Management: Python dotenv
- Deployment: Streamlit Community Cloud

## 10. Architecture Diagram

```mermaid
flowchart TD
    A[Customer Reviews CSV] --> B[Streamlit Upload]
    B --> C[Pandas Validation]
    C --> D[Data Cleaning]
    D --> E[Remove Personal Information]
    E --> F[Groq AI API]
    F --> G[Sentiment Classification]
    F --> H[Aspect Extraction]
    F --> I[Complaint Summarization]
    G --> J[JSON Validation]
    H --> J
    I --> J
    J --> K[Pandas Analysis]
    K --> L[Rating Comparison]
    K --> M[Sentiment Charts]
    K --> N[Results Dashboard]
    N --> O[CSV Download]
```

## 11. Build Order and Estimated Time

| Step | Task | Time |
|---|---|---|
| 1 | Create project folder and files | 10 min |
| 2 | Prepare customer reviews CSV | 15 min |
| 3 | Build Streamlit interface | 20 min |
| 4 | Implement Pandas validation | 20 min |
| 5 | Connect Groq API | 25 min |
| 6 | Implement sentiment classification | 25 min |
| 7 | Implement aspect extraction | 20 min |
| 8 | Implement complaint summarization | 15 min |
| 9 | Build charts and dashboard | 15 min |
| 10 | Add CSV download | 5 min |
| 11 | Test and fix errors | 10 min |

**Total Estimated Time: 3 Hours**

## 12. Final Project Folder Structure

```text
customer_review_sentiment_analyzer/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .env.example
├── .gitignore
│
├── data/
│   └── product_reviews.csv
│
├── prompts/
│   ├── sentiment_prompt.txt
│   ├── aspect_prompt.txt
│   └── complaint_prompt.txt
│
├── test-log.md
│
└── results/
    └── analyzed_reviews.csv
```

## 13. Deployment

**Platform:** Streamlit Community Cloud.

Deployment Steps:

1. Upload the project to GitHub.
2. Open Streamlit Community Cloud.
3. Connect the GitHub repository.
4. Select `app.py` as the main file.
5. Add `GROQ_API_KEY` in Streamlit App Secrets.
6. Deploy the application.
7. Test the live application with the sample CSV.
8. Verify sentiment analysis and CSV download.

## 14. Upload the Project to GitHub

1. Create a GitHub repository named `customer-review-sentiment-analyzer`.
2. Upload all project files.
3. Include `app.py` and `requirements.txt`.
4. Upload the sample CSV inside the `data/` folder.
5. Upload all AI prompts inside the `prompts/` folder.
6. Upload `.env.example`, without actual API keys.
7. Never upload `.env`.
8. Maintain meaningful Git commit history.

## 15. Connect GitHub Repository to Streamlit Cloud

1. Open Streamlit Community Cloud.
2. Sign in using GitHub.
3. Select New App.
4. Choose the customer review sentiment analyzer repository.
5. Select the main branch.
6. Select `app.py`.
7. Configure the Groq API key in App Secrets.
8. Deploy the application.

## 16. Testing and Improvement

**Testing Requirements:**

- Test at least 10 customer reviews.
- Test positive customer reviews.
- Test negative customer reviews.
- Test neutral customer reviews.
- Test sarcastic reviews.
- Test mixed sentiment reviews.
- Test Hinglish reviews.
- Test invalid JSON responses.
- Test API errors.
- Test CSV validation.

**Test Results:** Record Pass / Fail in `test-log.md`.

**Prompt Improvement:**

1. Run the initial sentiment analysis.
2. Identify incorrect or unclear sentiment results.
3. Make ONE prompt change.
4. Run the same test cases again.
5. Compare the results.
6. Report honestly whether the change improved the output.

## 17. Responsible AI and Evaluation

**Responsible AI:**

- Protect customer privacy.
- Remove names and emails before API submission.
- Do not upload confidential customer data.
- Reject invalid AI responses.
- Do not manually change invalid sentiment labels.
- Explain differences between ratings and AI sentiment.

**Evaluation Criteria:**

- Correct sentiment classification.
- Valid JSON output.
- Accurate aspect extraction.
- Useful complaint summaries.
- Agreement between sentiment and star ratings.
- Clear explanation of mismatches.
- Successful CSV upload and download.
- Proper error handling.

## 18. Final Submission Checklist

- [ ] `app.py` completed.
- [ ] `requirements.txt` created.
- [ ] Sample `product_reviews.csv` uploaded.
- [ ] Groq API connected successfully.
- [ ] Sentiment classification implemented.
- [ ] Product aspect extraction implemented.
- [ ] Top 3 complaints implemented.
- [ ] Sentiment charts displayed.
- [ ] CSV download working.
- [ ] JSON validation implemented.
- [ ] Privacy and security checks completed.
- [ ] At least 10 test cases recorded in `test-log.md`.
- [ ] README.md completed.
- [ ] GitHub repository uploaded.
- [ ] Streamlit deployment completed.
- [ ] Live application tested successfully.

**Project Name:** Customer Review Sentiment Analyzer

**Assignment ID:** AI-03

**Duration:** 3 Hours

**Technology Stack:** Python · Streamlit · Pandas · Groq API
