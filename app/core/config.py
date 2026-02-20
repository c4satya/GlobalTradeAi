from pydantic import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "GlobalTradeAI"
    DGFT_API_KEY: str
    ICEGATE_API_KEY: str
    GST_API_KEY: str
    NEO4J_URI: str
    NEO4J_USER: str
    NEO4J_PASSWORD: str

settings = Settings()
