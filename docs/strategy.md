# Initial Strategy Research Spec

## Market
Kalshi recurrent BTC 15-minute Up/Down (`KXBTC15M` family). Market discovery must query the API and inspect each contract's rules, open/close times, reference index, current status, and order book. Do not hard-code a market ticker or assume settlement is based on a generic exchange last trade.

## Objective
Estimate `P(Up at settlement | information available now)` and `P(Down)`; compare each estimate with the actual executable contract price and expected fees. Trade only when net expected value exceeds a configurable threshold and risk gates pass. No trade is a valid and often best signal.

## Candidate feature groups (research first; not yet proven predictive)
1. **BTC spot microstructure:** short-horizon returns, acceleration, realized volatility, range position, trade imbalance, bid/ask spread, depth imbalance, and sudden volume changes from a reliable exchange feed.
2. **Kalshi contract microstructure:** YES/NO bid depth, spread, book imbalance, recent price changes, liquidity, and time to expiry.
3. **Cross-market context:** BTC perpetual funding/open interest or liquid major-exchange futures basis if data is reliable and available; do not assume these predict the next 15 minutes.
4. **News/social sentiment:** headline sentiment and event classification with publication timestamps; use as a slower contextual feature, not a substitute for live price action. Avoid noisy, stale, duplicate, or unverified social posts.
5. **Regime/time features:** volatility regime, trend/chop detection, time remaining, and opening/closing window behavior.

## Initial model
Start with a transparent, calibrated baseline (logistic regression or similarly interpretable model) plus simple rule baselines. Compare against market-implied probability and a no-trade baseline. Keep feature importance and probability calibration visible. Do not begin with an LLM directly calling buy/sell.

## Validation
- Chronological train/validation/test splits; walk-forward evaluation; no random shuffling across time.
- Simulate decision latency, fill probability, spread, taker/maker fees, partial fills, and exits.
- Report net expectancy per trade, Brier score/log loss, calibration, win rate, max drawdown, trade frequency, exposure, and tail losses.
- Compare buy-and-hold contract outcomes, market-implied baseline, and no-trade.
- Paper trade live data before any real-money execution.

## Risk / exits
Initial defaults are conservative placeholders, not optimized recommendations. Limit one open position, risk budget per trade, daily loss, consecutive losses, and time-in-market. Define exits from contract price/edge decay, adverse movement, and time remaining; account for binary payout and the fact that a stop order may not fill at the desired price in a thin book.

## Agent roles
- Manager: turns user goals into bounded research tasks and summarizes decisions.
- Researcher: investigates indicators/data quality and cites evidence in the internal research log.
- Strategist: proposes feature/model changes and tests hypotheses.
- Risk reviewer: independently challenges edge estimates, fees, drawdown, and failure modes.
- Performance analyst: reviews paper-trade logs and suggests experiments.

Agents run sequentially through one local model initially. The fast deterministic trading loop is independent of the LLM.
