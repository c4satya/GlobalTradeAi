from app.knowledge_graph.neo4j_graph import TradeKnowledgeGraph
from app.integrations.dgft_client import DGFTClient

class LicenseEngine:

    async def check(self, hs_code, country):
        graph = TradeKnowledgeGraph()
        regulations = graph.get_regulations(hs_code, country)

        dgft = DGFTClient()
        license_status = await dgft.verify_license(hs_code)

        return {
            "regulations": regulations,
            "license_status": license_status
        }
