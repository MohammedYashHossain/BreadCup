from typing import Annotated

from fastapi import APIRouter, Query

from app.models import MarketComparison, MarketDetail, MarketSnapshot
from app.services.market_service import market_service

router = APIRouter(prefix="/api/markets", tags=["markets"])


@router.get("", response_model=list[MarketComparison])
def list_markets() -> list[MarketComparison]:
    return market_service.list_markets()


@router.get("/{ticker}", response_model=MarketDetail)
def get_market(ticker: str) -> MarketDetail:
    return market_service.get_market_detail(ticker)


@router.get("/{ticker}/snapshots", response_model=list[MarketSnapshot])
def get_market_snapshots(
    ticker: str,
    limit: Annotated[int, Query(ge=1, le=100)] = 25,
) -> list[MarketSnapshot]:
    return market_service.get_snapshots(ticker=ticker, limit=limit)
