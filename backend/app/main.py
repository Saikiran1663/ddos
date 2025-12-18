from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import get_settings
from app.core.logging import setup_logging

setup_logging()
settings = get_settings()

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# CORS Config
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from app.api import traffic, dashboard, blocked_ips, alerts

app.include_router(traffic.router, prefix="/api/v1/traffic", tags=["traffic"])
app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["dashboard"])
app.include_router(blocked_ips.router, prefix="/api/v1/blocked", tags=["blocked"])
app.include_router(alerts.router, prefix="/api/v1/alerts", tags=["alerts"])

@app.get("/")
async def root():
    return {
        "message": "Simulated Network Firewall & SOC Platform API",
        "status": "active",
        "simulation_mode": settings.SIMULATION_MODE
    }

@app.get("/health")
async def health_check():
    return {"status": "ok"}
