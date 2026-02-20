from app.integrations.sanctions_client import SanctionsClient
from app.ml.risk_model import RiskModel

class RiskEngine:

    async def score(self, payload, hs_code):

        sanctions = await SanctionsClient().check(payload.destination_country)

        model_score = RiskModel().predict([
            payload.quantity,
            payload.product_cost
        ])

        final_score = model_score + (20 if sanctions else 0)

        return min(final_score, 100)
