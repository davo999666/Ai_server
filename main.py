from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from routes.auth import router as auth_router
from routes.generate import router as gen_router
from routes.models import router as list_models

app = FastAPI(title="Ollama API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "https://ai-client-pi.vercel.app",
        "https://ai-client-nnka85241-davids-projects-f761a86d.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api")
app.include_router(gen_router, prefix="/api")
app.include_router(list_models, prefix="/api")


@app.get("/health")
def health():
    return {"status": "ok"}


# 👇 This allows: python main.py
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=False)

#   uvicorn main:app --reload
