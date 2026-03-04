from fastapi import APIRouter, HTTPException
import os
import ollama

router = APIRouter()

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
client = ollama.Client(host=OLLAMA_HOST)

@router.get("/models")
def list_models():
    try:
        response = client.list()
        models = [
            {
                "name": m.get("model"),
                "params": (m.get("details") or {}).get("parameter_size"),
                "quant": (m.get("details") or {}).get("quantization_level"),
                "family": (m.get("details") or {}).get("family"),
                "modified_at": m.get("modified_at"),
                "size": m.get("size"),
            }
            for m in response.get("models", [])
        ]
        return {"models": models}
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Ollama error: {e} (OLLAMA_HOST={OLLAMA_HOST})")