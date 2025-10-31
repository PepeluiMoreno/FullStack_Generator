# app/main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Any, Dict, List
import json, sys
from app.generator import generate_models_py

app = FastAPI(title="codegen-service", version="1.0.0")

class CodegenRequest(BaseModel):
    metamodel: Dict[str, Any]

class CodegenResponse(BaseModel):
    files: List[Dict[str, str]]
    diagnostics: List[str] = []

@app.post("/v1/codegen/models", response_model=CodegenResponse)
def codegen_models(req: CodegenRequest) -> CodegenResponse:
    try:
        content, diags = generate_models_py(req.metamodel)
        return CodegenResponse(files=[{"path":"backend/models/models.py","content":content}], diagnostics=diags)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    meta = json.load(sys.stdin)
    content, diags = generate_models_py(meta)
    sys.stdout.write(content)
