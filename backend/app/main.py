from fastapi import FastAPI

app = FastAPI(
    title="Academic Optimization Platform",
    description="AI-powered adaptive academic recovery and optimization system",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Academic Optimization Platform API is running!"
    }