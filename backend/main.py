from fastapi import FastAPI

app = FastAPI(title="LedgerLens API", version="0.1.0")


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "models": {
            "supervised": "not-loaded",
            "unsupervised": "not-loaded",
        },
    }