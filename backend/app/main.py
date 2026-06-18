from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.health import router as health_router
from app.api.markets import router as markets_router
from app.api.simulation import router as simulation_router
from app.config import settings
from app.database import init_db

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(markets_router)
app.include_router(simulation_router)


@app.on_event("startup")
def on_startup() -> None:
    init_db()
