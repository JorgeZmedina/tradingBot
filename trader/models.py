from dataclasses import dataclass
from datetime import datetime
from typing import Literal

Side = Literal["yes", "no"]

@dataclass(frozen=True)
class MarketSnapshot:
    ticker: str
    title: str
    yes_bid: float
    yes_ask: float
    no_bid: float
    no_ask: float
    seconds_to_expiry: int
    observed_at: datetime

@dataclass(frozen=True)
class Signal:
    ticker: str
    side: Side
    fair_probability: float
    entry_price: float
    edge_before_fees: float
    confidence: float
    rationale: str

@dataclass
class PaperPosition:
    ticker: str
    side: Side
    entry_price: float
    contracts: int
    opened_at: datetime
    max_loss_usd: float
    exit_target: float
    stop_price: float
    status: Literal["open", "closed"] = "open"
