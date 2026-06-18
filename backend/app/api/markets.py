from fastapi import APIRouter

from app.models import MarketComparison, MarketDetail
from app.services.market_service import market_service

router = APIRouter(prefix="/api/markets", tags=["markets"])


@router.get("", response_model=list[MarketComparison])
def list_markets() -> list[MarketComparison]:
    return market_service.list_markets()


@router.get("/{ticker}", response_model=MarketDetail)
def get_market(ticker: str) -> MarketDetail:
    return market_service.get_market_detail(ticker)
