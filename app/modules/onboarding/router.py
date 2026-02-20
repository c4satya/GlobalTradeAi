from fastapi import APIRouter
from app.schemas.request_models import OnboardingRequest
from app.modules.onboarding.service import OnboardingService

router = APIRouter()

@router.post("/")
async def smart_onboarding(payload: OnboardingRequest):
    service = OnboardingService()
    return await service.process(payload)
