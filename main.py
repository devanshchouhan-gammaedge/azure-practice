from fastapi import FastAPI

app = FastAPI(
    title="Azure App Service Demo",
    description="My first FastAPI application hosted on Azure",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Hello! My FastAPI application is running."
    }

@app.get("/about")
def about():
    return {
        "application": "Azure App Service Demo",
        "framework": "FastAPI",
        "status": "Running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
