"""FastAPI entrypoint."""

from fastapi import FastAPI

app = FastAPI(title="fda-510k-rag")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
