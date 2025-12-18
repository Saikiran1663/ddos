from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    PROJECT_NAME: str = "Simulated Network Firewall & SOC Platform"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Simulation Settings
    SIMULATION_MODE: bool = True
    SIMULATED_LATENCY_MS: int = 5
    
    # Cors
    BACKEND_CORS_ORIGINS: list[str] = ["http://localhost:5173", "http://localhost:3000"]

    class Config:
        case_sensitive = True

@lru_cache()
def get_settings():
    return Settings()
