from fastapi import FastAPI

app = FastAPI(
    title = "AutoJob",
    description = "AI powered job search automation",
    version = "0.1.0"
)

@app.get("/")
async def root():
    return{
        "application": "AutoJob",
        "status": "running"
    }
@app.get("/health")
async def  healath():
    return{
        "status": "healthy"
    }
