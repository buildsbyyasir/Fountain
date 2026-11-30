from __future__ import annotations
from typing import Any
from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel, ConfigDict, Field
from app.domain import run_tool, run_analytics

APP_NAME = "Fountain Python Service"
app = FastAPI(title=APP_NAME, version="1.0.0", description='Frontline recruitment workflows, candidate-fit scoring, and PDF/DOCX/TXT resume extraction.')

class ExecuteRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    tool: str = Field(min_length=1, max_length=80)
    input: dict[str, Any] = Field(default_factory=dict)

class AnalyticsRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    data: dict[str, Any] = Field(default_factory=dict)

@app.get("/health")
def health():
    return {"status": "ok", "service": APP_NAME}

@app.get("/api/v1/capabilities")
def capabilities():
    return {"service": APP_NAME, "tool": "candidate_fit", "analytics": "project-specific"}

@app.post("/api/v1/tools/execute")
def execute_tool(request: ExecuteRequest):
    try:
        return {"tool": request.tool, "result": run_tool(request.tool, request.input)}
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

@app.post("/api/v1/analytics/{action}")
def analytics(action: str, request: AnalyticsRequest):
    try:
        return {"action": action, "result": run_analytics(action, request.data)}
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.post("/api/v1/resumes/parse")
async def parse_resume(file: UploadFile = File(...)):
    name = (file.filename or "").lower()
    raw = await file.read(10 * 1024 * 1024 + 1)
    if len(raw) > 10 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="Resume file exceeds 10 MB.")
    try:
        if name.endswith(".pdf"):
            from io import BytesIO
            from pypdf import PdfReader
            text = "\n".join(page.extract_text() or "" for page in PdfReader(BytesIO(raw)).pages)
        elif name.endswith(".docx"):
            from io import BytesIO
            from docx import Document
            text = "\n".join(p.text for p in Document(BytesIO(raw)).paragraphs)
        elif name.endswith(".txt"):
            text = raw.decode("utf-8-sig")
        else:
            raise HTTPException(status_code=415, detail="Supported formats: PDF, DOCX and TXT.")
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=422, detail="Could not extract text from this resume.") from exc
    if not text.strip():
        raise HTTPException(status_code=422, detail="No selectable text found. Scanned PDFs require OCR and are not supported by this endpoint.")
    try:
        return {"filename": file.filename, "text": text[:100000], "analysis": run_analytics("resume-text-analysis", {"text": text})}
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
