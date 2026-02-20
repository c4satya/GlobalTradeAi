from fastapi import FastAPI
from app.modules.onboarding.router import router as onboarding_router

app = FastAPI(title="GlobalTradeAI")

app.include_router(onboarding_router, prefix="/onboarding")

@app.get("/")
def health():
    return {"status": "GlobalTradeAI running"}
