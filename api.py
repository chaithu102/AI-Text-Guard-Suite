from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from orchestrator import ModelManager
from contextlib import asynccontextmanager

# Global model manager instance
manager = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global manager
    print("Loading AI Text Guard models...")
    manager = ModelManager()
    yield
    print("Shutting down...")

app = FastAPI(
    title="AI Text Guard | Sentinel API",
    description="High-performance REST API for Spam, Gibberish, and Medical text detection.",
    version="1.0.0",
    lifespan=lifespan
)

# Request/Response Models
class TextRequest(BaseModel):
    text: str

class BatchRequest(BaseModel):
    texts: List[str]

class DetectionResult(BaseModel):
    label: str
    confidence: float
    raw_result: int

class AnalysisResponse(BaseModel):
    text: str
    results: dict[str, DetectionResult]

@app.get("/")
async def root():
    return {
        "status": "online",
        "service": "AI Text Guard Sentinel API",
        "models": ["spam", "gibberish", "medical"],
        "docs": "/docs"
    }

@app.post("/v1/analyze", response_model=AnalysisResponse)
async def analyze_text(request: TextRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    try:
        results = manager.predict_all(request.text)
        return {
            "text": request.text,
            "results": results
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/v1/batch", response_model=List[AnalysisResponse])
async def analyze_batch(request: BatchRequest):
    if not request.texts:
        raise HTTPException(status_code=400, detail="Text list cannot be empty")
    
    final_results = []
    for text in request.texts:
        if not text.strip():
            continue
        try:
            results = manager.predict_all(text)
            final_results.append({
                "text": text,
                "results": results
            })
        except Exception:
            # Skip errors in batch to keep processing
            continue
            
    return final_results

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
