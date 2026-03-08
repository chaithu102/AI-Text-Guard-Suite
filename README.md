# AI Text Guard Suite 🛡️

A comprehensive text classification and security suite that combines multiple machine learning models into a unified interface and API.

## 🛑 The Problem

In an era of massive unstructured data, digital platforms face three major challenges:

1.  **Data Pollution**: Bots and random character sequences (Gibberish) clutter databases and disrupt analysis.
2.  **Malicious Noise**: Unsolicited marketing and phishing (Spam) threaten user safety and experience.
3.  **Critical Misclassification**: High-value domain-specific content (Medical) often gets lost in the noise, leading to missed opportunities or safety risks.

Managing separate models for each of these tasks is complex and inefficient for both developers and moderators.

## 🛠️ The Solution: AI Text Guard Suite

The AI Text Guard Suite solves this by providing a multi-layered "security checkpoint" that processes any text through all three detection layers simultaneously, offering a unified score and clear action points.

## 🌟 Key Features

### 1. Guardian Dashboard (Streamlit)

A professional web-based interface for human-in-the-loop analysis.

- **Unified Guard**: Enter any text to get simultaneous predictions for Spam, Gibberish, and Medical status.
- **Batch Auditor**: Upload CSV/Excel files to process large datasets and download annotated results.

### 2. Sentinel API (FastAPI)

A high-performance REST API for developer integration.

- **REST Endpoints**: `/v1/analyze` and `/v1/batch` for real-time model access.
- **Interactive Docs**: Built-in Swagger UI for testing at `/docs`.

### 3. Orchestration Layer

A centralized `ModelManager` that ensures consistent preprocessing and inference across all platforms.

---

## 🚀 Getting Started

### Installation (using uv)

1. **Initialize Environment**:

   ```bash
   uv init
   ```

2. **Activate Environment**:

   ```bash
   .venv/Scripts/activate
   ```

3. **Install Dependencies**:
   ````bash
   uv add -r requirements.txt
   ```

#### 🖥️ Frontend (Guardian Dashboard)

Launch the visual interface for manual checks and batch processing:

```bash
python -m streamlit run main.py
```

#### ⚙️ Backend (Sentinel API)

Launch the REST API server for programmatic access:

```bash
uvicorn api:app --reload
```

## 📁 Project Structure

- `main.py`: Streamlit dashboard implementation.
- `api.py`: FastAPI implementation.
- `orchestrator.py`: Unified model loading and prediction logic.
- `medical/`, `spam/`, `gibberish/`: Model and vectorizer storage folders.

## 📊 Models Included

- **Spam Detection**: Identifies unsolicited or malicious messages.
- **Gibberish Detection**: Detects non-meaningful or random character sequences.
- **Medical Detection**: Specifically identifies medical-related queries and information.
