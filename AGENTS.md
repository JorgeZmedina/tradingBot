# Agent Instructions

You are helping build a paper-first Kalshi BTC 15-minute Up/Down trading system.

## Safety and correctness
- Never implement or enable real-money order placement unless the user explicitly asks after paper validation.
- Keep `paper` mode the default. Live mode must require explicit config, a second confirmation, hard caps, and a kill switch.
- Never put API keys, private keys, `.env` contents, account data, or secrets in code, logs, tests, or Git.
- Never let an LLM block market-data processing, signal evaluation, position monitoring, or exits.
- AI agents may propose research/parameter changes; deterministic tests and validation must gate deployment.
- Do not claim profitability, low risk, or a high win rate without robust out-of-sample evidence net of fees and realistic fills.

## Trading model
- Target Kalshi BTC 15-minute Up/Down contracts (series `KXBTC15M`), verify current market rules/tickers from the API instead of assuming a fixed ticker.
- Settlement is based on the specified CF Benchmarks BRTI reference averages; load the exact contract rules and compare the correct opening/closing reference values.
- Model probability of Up and compare to executable YES/NO prices; compute fee-aware expected value. Never confuse spot exchange prices with Kalshi settlement index.
- Sentiment features must be timestamped and evaluated only using information available at decision time; avoid look-ahead and leakage.
- Include spread, depth, latency, fees, order type, and slippage assumptions in backtests.

## Engineering workflow
- Use Python 3.10+; type-hint code and add tests for logic and edge cases.
- Prefer small modules, pure calculations, explicit interfaces, and SQLite event logs.
- Before modifying code: inspect the relevant files, state a concise plan, then implement and run tests.
- After changes: run `pytest`, report what changed and what tests passed/failed.
- Use VS Code or terminal-based coding agents; changes must be reviewed before merge.
