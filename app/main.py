from fastapi import FastAPI

app = FastAPI(title="Jordan Research Map")


@app.get("/health")
def health():
    return {"status": "ok"}