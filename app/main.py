from fastapi import FastAPI
from app.customers import router as customers_router

app = FastAPI(title="Jira Agent Demo API")

app.include_router(customers_router, prefix="/customers", tags=["customers"])


@app.get("/health")
async def health():
    return {"status": "healthy"}
