import pytest
from trader.edge import binary_contract_edge
from trader.risk import RiskLimits, RiskState, allow_new_trade

def test_binary_edge():
    assert binary_contract_edge(0.60, 0.50, 0.02) == pytest.approx(0.08)

def test_rejects_invalid_probability():
    with pytest.raises(ValueError):
        binary_contract_edge(1.2, 0.5)

def test_daily_loss_circuit_breaker():
    ok, reason = allow_new_trade(RiskState(daily_pnl_usd=-5.0), RiskLimits())
    assert not ok
    assert "Daily loss" in reason

def test_kill_switch_blocks_trade():
    ok, _ = allow_new_trade(RiskState(trading_enabled=False), RiskLimits())
    assert not ok
