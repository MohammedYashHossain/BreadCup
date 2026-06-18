from fastapi import APIRouter

from app.config import settings
from app.models import SimulationRequest, SimulationResponse
from app.simulation.monte_carlo import run_tournament_simulation

router = APIRouter(prefix="/api", tags=["simulation"])


@router.post("/simulate", response_model=SimulationResponse)
def simulate(request: SimulationRequest) -> SimulationResponse:
    results = run_tournament_simulation(request.simulations, settings.random_seed)
    return SimulationResponse(simulations=request.simulations, results=list(results))
