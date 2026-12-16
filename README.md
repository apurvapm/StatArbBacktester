# StatArb Backtester: V/MA Pairs Trading

A pairs-trading research stack built from scratch in Python for **Visa (V) / Mastercard (MA)**. It doesn't use Backtrader, Zipline, vectorbt or any other backtesting framework. Everything is implemented directly: cointegration testing, half-life estimation, signal generation, a Kalman-filter hedge ratio, the event-driven execution engine, cost modelling and performance metrics.

The project follows a strict three-way time split. The model is fit on 2015–2021, every tuning decision is made on 2022–2023, and 2024 onward is held back as a final test.

---

## Module map

| File | What it does |
|---|---|
| `config.py` | All tunable constants: tickers, date splits, entry/exit/stop thresholds, window and holding-period multipliers, costs |
| `data_loader.py` | Downloads adjusted closes from Yahoo Finance (cached to `data_cache/*.csv`), aligns both tickers, splits in-sample/out-of-sample |
| `pair_selection.py` | Engle–Granger step: OLS hedge ratio (α, β), ADF stationarity test on the spread, half-life from an AR(1) regression |
| `signal_generator.py` | Entry/exit state machine (`generate_position`), standalone rolling z-score, reference (vectorised) 1-D and 2-D Kalman filters |
| `KalmanFilter.py` | `Strategy`: bar-by-bar signal generation. Fits the window and holding limit from the half-life, keeps the static or Kalman hedge ratio, applies the time stop and the post-stop cooldown. Also contains `AssetDataLoader` |
| `backtester.py` | `ExecutionEngine`: event-driven loop. Fills at t+1, applies costs, tracks cash and positions, logs every trade with its entry/exit z-score and exit reason |
| `costs.py` | Transaction cost, slippage and daily short-borrow cost |
| `metrics.py` | `PerformanceVisualizer` (Sharpe, Sortino, drawdown, win rate, profit factor, PnL by exit reason, plots) and `split_validation_test` |
| `strategy_search.py` | Grid over hedge-ratio mode × stop-loss level, scored on the **validation window only** |
| `main.py` | Full pipeline with plots and a 50/50 buy-and-hold benchmark |
| `test_*.py` | pytest suite (25 tests) |

---

## Methodology

### 1. Pair relationship (fit on 2015–2021 only)
- **Hedge ratio:** OLS of `V = α + β·MA` on in-sample prices.
- **Stationarity:** ADF test on the in-sample spread (p ≈ 0.0013).
- **Half-life:** AR(1) regression `Δs_t = θ·s_{t-1} + c`, half-life = `−ln 2 / θ` ≈ **25.3 trading days**.

### 2. Parameters derived from the half-life
- **Z-score window** = 3 × half-life, clamped to [30, 250] → **76 days**. If the window is shorter than the half-life, the rolling mean chases the spread, and z "reverts" because the mean re-centres rather than because the spread actually returns.
- **Time stop** = 2 × half-life, capped at 120 → **51 days**. Under an OU process about 75% of the reversion is done within two half-lives. The time stop also catches slow blow-outs where the rolling std grows with the spread, so the z-stop never fires.

### 3. Signal (computed on bar t, from data up to and including t)
- `z_t = (spread_t − mean) / std`, with mean and std taken over the previous 76 spreads (today's value is excluded from its own baseline).
- **Entry:** short the spread if `2.0 ≤ z < STOP_LOSS_Z`; long the spread if `−STOP_LOSS_Z < z ≤ −2.0`. No new trade opens at or past the stop level, because it would be stopped out the next bar.
- **Exit:** mean reversion when z crosses back inside ±0.5.
- **Stop-loss:** `|z| ≥ 3.5`.
- **Time stop:** forced exit after 51 days in a trade.
- **Cooldown:** after a stop-loss or time-stop exit, no new entry until `|z| < 0.5`. This prevents re-entering the same failed bet the next day.

### 4. Hedge ratio modes
| Mode | Description |
|---|---|
| `static` | In-sample OLS β, fixed for the whole trading period (the default in `backtester.py`) |
| `kalman_1d` | Random-walk Kalman filter on β with α fixed; Q = R × 1e-9 |
| `kalman_2d` | Kalman filter on the state [β, α]; Q = diag(1e-4, 0.05) |

All Kalman variants update one bar at a time using only data up to that bar. `test_kalman_filter.py` checks that changing future prices never changes past β estimates.

### 5. Execution
- A signal on bar t is **filled at bar t+1's close**, never on the bar that generated it.
- **Sizing:** the V leg uses the full current equity; the MA leg is `−β × shares_V`. The hedge is in share terms (price-level β), not dollar-neutral.
- **Costs:** 5 bps transaction cost per leg, 3 bps slippage, 3% annualised borrow on the short leg (accrued daily, /252).
- **Exit reasons** are logged as the strategy's real reason: `mean_reversion`, `stop_loss`, `time_stop`, or `end_of_data`.
- A trade still open on the last bar is **closed at that bar's price, with costs, and logged as `end_of_data`**, so the trade log reconciles exactly with the equity curve.

### 6. Data splits
| Window | Dates | Use |
|---|---|---|
| In-sample | 2015-01-02 → 2021-12-31 | Fit α, β, ADF, half-life, Kalman R |
| Validation | 2022-01-03 → 2023-12-31 | **All tuning and model choices** |
| Test | 2024-01-02 → 2026-06-30 | Held out; reported, never tuned on |

---

## Current results

$100k starting capital, stop-loss 3.5, all costs included. Source data: Yahoo Finance adjusted closes, 2,889 trading days.

### Validation window (2022–2023), the window used for decisions
| Mode | Net PnL | Gross PnL | Costs | Sharpe | Max DD | Trades | Win rate |
|---|---|---|---|---|---|---|---|
| **static** | **+$17,413** | +$21,979 | $4,566 | **1.47** | −2.0% | 8 | 100% |
| kalman_1d | +$7,834 | +$11,691 | $3,858 | 0.90 | −2.7% | 7 | 71% |
| kalman_2d | −$3,716 | +$1,274 | $4,990 | −0.44 | −7.2% | 16 | 31% |

### Full out-of-sample run (2022 to mid-2026, includes the held-out test period)
| Mode | Net PnL | Gross PnL | Costs | Sharpe | Max DD | Trades | Win rate |
|---|---|---|---|---|---|---|---|
| **static** | **+$17,006** | +$28,564 | $11,558 | **0.63** | −8.6% | 18 | 83% |
| kalman_1d | −$5,675 | +$4,419 | $10,094 | −0.22 | −14.5% | 17 | 53% |
| kalman_2d | −$6,630 | +$5,401 | $12,031 | −0.42 | −11.4% | 39 | 36% |

Static full run by exit reason: mean_reversion 16 trades (+$29.5k), time_stop 1 (−$6.7k), end_of_data 1 (−$5.8k, a short still open on 2026-06-30, marked to market).

### What made it profitable (static β, full out-of-sample run)
| Step | Net PnL | Sharpe | Trades |
|---|---|---|---|
| Baseline: 20-day z window, no time stop | −$27,121 | −0.94 | 71 |
| + window = 3 × half-life (76 d) | +$11,404 | 0.40 | 24 |
| + time stop (51 d) | +$14,119 | 0.50 | 25 |
| + no entry at or past the stop | +$16,778 | 0.59 | 19 |
| + cooldown after stop/time-stop | +$17,006 | 0.63 | 18 |

Almost all of the turnaround comes from the **half-life-derived z-score window**. With a 20-day window the strategy traded about 3× as often, its costs ($24k) swamped a near-zero gross edge, and stops fired on moves that would have reverted. The later steps are smaller risk-control improvements.

