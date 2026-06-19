import os

from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "BreadCup API"
    frontend_origin: str = os.getenv("FRONTEND_ORIGIN", "http://localhost:3000")
    default_simulations: int = int(os.getenv("DEFAULT_SIMULATIONS", "20000"))
    random_seed: int = int(os.getenv("RANDOM_SEED", "42"))


settings = Settings()
