from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "BreadCup API"
    frontend_origin: str = "http://localhost:3000"
    default_simulations: int = 20_000
    random_seed: int = 42


settings = Settings()
