from dataclasses import dataclass

@dataclass(frozen=True)
class RiskLimits:
    max_trade_risk_usd: float = 1.0
    max_daily_loss_usd: float = 5.0
    max_open_positions: int = 1
    max_consecutive_losses: int = 4

@dataclass(frozen=True)
class RiskState:
    daily_pnl_usd: float = 0.0
    open_positions: int = 0
    consecutive_losses: int = 0
    trading_enabled: bool = True

def allow_new_trade(state: RiskState, limits: RiskLimits) -> tuple[bool, str]:
    if not state.trading_enabled:
        return False, "Trading disabled by operator or kill switch"
    if state.daily_pnl_usd <= -abs(limits.max_daily_loss_usd):
        return False, "Daily loss limit reached"
    if state.open_positions >= limits.max_open_positions:
        return False, "Open-position limit reached"
    if state.consecutive_losses >= limits.max_consecutive_losses:
        return False, "Consecutive-loss circuit breaker triggered"
    return True, "Risk checks passed"
