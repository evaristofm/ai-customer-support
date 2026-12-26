from fastapi import FastAPI

app = FastAPI(
    title="AI customer support",
    description="AI-powered customer support application",
    version="1.0.0",
)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
