from neo4j import GraphDatabase
from app.core.config import settings

class TradeKnowledgeGraph:

    def __init__(self):
        self.driver = GraphDatabase.driver(
            settings.NEO4J_URI,
            auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD)
        )

    def get_regulations(self, hs_code, country):
        query = """
        MATCH (h:HS {code:$hs})-[:REGULATED_IN]->(c:Country {name:$country})
        RETURN c
        """
        with self.driver.session() as session:
            return session.run(query, hs=hs_code, country=country).data()
