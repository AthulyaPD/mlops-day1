from fastapi import FastAPI

# Initialize the app
app = FastAPI()

# Define a basic GET endpoint
@app.get("/health")
def health_check():
    return {"status": "API is live!", "message": "Ready for ML models!"}