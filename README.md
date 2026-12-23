# Bitcoin 15-Minute Agentic Trading Desk

Research-first, paper-trading scaffold for a Kalshi BTC 15-minute scalping system. Fast deterministic Python handles market data, indicators, risk, entry/exit logic and order state. Sequential AI agents research, critique strategy, review trades, and interact with you through a local dashboard/chat. One local LLM at a time.

**Current status: no live trading.** Validate data, fees, contract settlement, paper results, and risk controls before any real-money use. No guaranteed low-risk profit.

## Roadmap
1. Core config, models, tests, and risk/fee-aware signal logic.
2. Historical replay and paper simulator.
3. Kalshi read-only market data.
4. Local model adapter and sequential Manager/Research/Strategy/Risk/Review agents.
5. Dashboard, chat, trade journal, and performance feedback.
6. Forward paper testing; live execution only after explicit approval, hard limits, and kill switch.

## Design rules
- Trading/exits never wait for an LLM response.
- AI outputs proposals, not unchecked orders; deterministic validation gates actions.
- Optimize net expectancy and drawdown, not just win rate.
- Log signals, decisions, fills, strategy versions, and outcomes.
- Never commit API keys or `.env` files.

## Windows quick start (Python 3.10+)
```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install -e .
pytest
```

Config: `config.toml`. Secrets: environment variables or ignored local `.env`.
