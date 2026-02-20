import httpx
from app.core.config import settings

class DGFTClient:

    async def verify_license(self, hs_code):

        async with httpx.AsyncClient() as client:
            response = await client.get(
                "https://dgft.gov.in/api/license",
                headers={"Authorization": settings.DGFT_API_KEY},
                params={"hs_code": hs_code}
            )

        return response.json()
