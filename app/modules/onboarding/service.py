from app.modules.hs_classifier.service import HSClassifierService
from app.modules.license_engine.service import LicenseEngine
from app.modules.cost_engine.service import CostEngine
from app.modules.time_predictor.service import TimePredictor
from app.modules.risk_engine.service import RiskEngine

class OnboardingService:

    async def process(self, payload):

        hs_code = HSClassifierService().classify(payload.product_description)

        license_info = await LicenseEngine().check(hs_code, payload.destination_country)

        cost = await CostEngine().estimate(payload, hs_code)

        time_estimate = await TimePredictor().predict(payload, hs_code)

        risk = await RiskEngine().score(payload, hs_code)

        return {
            "hs_code": hs_code,
            "licenses": license_info,
            "cost_estimate": cost,
            "time_estimate": time_estimate,
            "risk_score": risk
        }
