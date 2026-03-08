# AI Text Guard Suite 🛡️

A comprehensive text classification and security suite that combines multiple machine learning models into a unified interface and API.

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
   ````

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
- `test_api.py`: Script to verify API functionality.
- `test_pipeline.py`: Script to verify the unified model manager.

## 📊 Models Included

- **Spam Detection**: Identifies unsolicited or malicious messages.
- **Gibberish Detection**: Detects non-meaningful or random character sequences.
- **Medical Detection**: Specifically identifies medical-related queries and information.
