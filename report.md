# V/MA Pairs Trading Backtest — Diagnostic Report

## Context

The backtester (Phases 1-5) was built end-to-end and run out-of-sample
(2022-01-01 to 2026-07-01) on the V/MA pair, using a hedge ratio and
cointegration relationship fit in-sample (2015-01-01 to 2021-12-31).
Every configuration tested produced a net loss. This report documents the
diagnostic investigation into why, and identifies a specific, well-supported
root cause.

## 1. Baseline results across configurations

Two position-sizing schemes (fixed notional per trade vs. compounding off
current cash) and four beta configurations (static beta, and Kalman filter
dynamic beta at Q = R×1e-9, R×1e-10, R×1e-11) were tested:

| Config | Sizing | End | Net P&L | Total Costs | Gross P&L | Trades |
|---|---|---|---|---|---|---|
| Kalman Q=1e-9 | Fixed | 66,064 | -33,936 | 26,542 | -7,394 | 74 |
| Kalman Q=1e-10 | Fixed | 62,985 | -37,015 | 26,553 | -10,461 | 73 |
| Kalman Q=1e-11 | Fixed | 70,290 | -29,710 | 26,229 | -3,481 | 72 |
| Static beta | Fixed | 71,178 | -28,822 | 25,678 | -3,143 | 70 |
| Kalman Q=1e-9 | Compounding | 70,607 | -29,393 | 23,300 | -6,094 | 74 |
| Kalman Q=1e-10 | Compounding | 68,446 | -31,554 | 22,730 | -8,824 | 73 |
| Kalman Q=1e-11 | Compounding | 73,695 | -26,305 | 23,202 | -3,103 | 72 |
| Static beta | Compounding | 74,341 | -25,659 | 22,603 | -3,056 | 70 |

**Findings:**
- Static beta outperforms every tested Kalman configuration, in both sizing
  schemes. Performance improves monotonically as Q shrinks toward zero
  (Kalman beta approaching static beta), consistent with the beta drift
  identified as operating on a multi-year timescale — much slower
  than the strategy's typical 1-3 week trade holding period, so day-to-day
  beta reactivity mostly adds noise rather than captured signal.
- Compounding sizing improves Net P&L over fixed sizing in every row, but
  Gross P&L is essentially unchanged — this is a mechanical effect (smaller
  positions after losses reduce both dollar loss and dollar cost drag), not
  evidence of a better signal.
- **Gross P&L (before any costs) is negative in every single configuration.**
  This rules out "good signal, bad costs" — the raw signal itself has
  negative expectancy on this pair/period.

## 2. Exit-reason breakdown identifies the stop-loss as the dominant loss driver

Using Kalman Q=1e-9, compounding (representative run):

| Exit type | Count | Win rate | Avg P&L | Total P&L |
|---|---|---|---|---|
| mean_reversion | 57 (77%) | 52.6% | -$137.87 | -$7,858 |
| stop_loss | 17 (23%) | 11.8% | -$1,266.76 | -$21,535 |

Stop-loss trades are less than a quarter of all trades but account for 73%
of total losses, with an average loss ~9x worse than a normal exit.
Mean-reversion exits are close to breakeven with a >50% win rate — the core
signal isn't badly broken, but the stop-loss mechanism is actively
destroying capital rather than protecting it.

Supporting evidence: `plot_spread_and_signals` shows the spread climbing
from ~$10 (2022) to over $40 (2026) — a sustained multi-year trend, not
oscillation around a fixed level. `plot_drawdown` shows the strategy
underwater for 1076 of ~1150 trading days (93%+ of the entire backtest) —
the signature of a slow structural drift working against the strategy
throughout, not periodic bad luck.

## 3. Out-of-sample cointegration test — root cause identified

Re-running the Phase 2 Engle-Granger test on the out-of-sample period alone
(2022-2026) instead of in-sample (2015-2021):

| | In-sample (2015-2021) | Out-of-sample (2022-2026) |
|---|---|---|
| Beta | 0.5531 | 0.6186 |
| **Intercept (alpha)** | **+22.07** | **-5.06** |
| ADF p-value | 0.0013 | 0.0911 |
| Half-life | 25.27 days | 44.20 days |

**This is the root cause.** The intercept didn't just drift — it flipped
sign, a ~$27 shift. Since the spread formula (`A - beta*B`) deliberately
drops alpha (Phase 2/3 assumption: "it's a constant that washes out in the
z-score"), a ~$27 structural shift in the true equilibrium level directly
explains the trending spread: a 20-day rolling window cannot compensate for
an offset this large. The out-of-sample ADF p-value (0.09, above the
standard 0.05 threshold) and near-doubled half-life (44 vs 25 days) further
show the relationship is also structurally weaker and slower in this
regime, not just offset.

## 4. STOP_LOSS_Z sensitivity sweep

Tested at STOP_LOSS_Z = 3.5 (baseline), 4.5, 5, 6, 8 (with Kalman Q=1e-9,
compounding) and 5, 10 (without Kalman):

| STOP_LOSS_Z | Kalman? | Net P&L | Gross P&L | Trades (MR/SL) | Sharpe | Max DD |
|---|---|---|---|---|---|---|
| 3.5 | Yes | -29,393 | -6,094 | 57/17 | -1.042 | -33.34% |
| 4.5 / 5 | Yes | -23,736 | -3,081 | 57/4 | -0.797 | -28.00% |
| 6 | Yes | -23,561 | -3,357 | 57/2 | -0.787 | -27.84% |
| 8 | Yes | -22,241 | -2,524 | 57/0 | -0.728 | -26.58% |
| 5 | No | -23,315 | -3,233 | 54/4 | -0.760 | -23.68% |
| 10 | No | -21,779 | -2,643 | 54/0 | -0.692 | -22.15% |

Loosening the stop-loss monotonically improves every metric. At
STOP_LOSS_Z=8-10, stop-losses stop triggering almost entirely — yet Gross
P&L remains negative. **Conclusion:** the tight 3.5 threshold was real,
avoidable damage on top of a smaller underlying negative edge — consistent
with #3: even without premature stop-outs, a relationship that's weaker and
slower out-of-sample doesn't offer a robust edge on its own.

## 5. High Q Kalman results cannot be trusted 

A wide Q-multiplier sweep (1e-11 to 1000, Kalman + compounding) showed Gross
P&L turning positive at Q ≥ 1e-5 (e.g. +$13,363 at Q=1e-5). 
This cannot be adopted directly:

- **Mechanism concern:** The Kalman filter appears to saturate at high
  Q — beta becomes maximally reactive, chasing the current price ratio
  almost exactly each day. This forces the spread near zero by
  construction, which can produce backtest-flattering z-score behavior
  without representing genuine, tradeable economic structure.
- Noise Capturing: The sweep is not smooth. Q=1e-8 is the worst
  result in the entire table (-$19,997 gross), sandwiched between
  less-bad neighbors (1e-7: -$14,216; 1e-9: -$6,094). Such sensitivity , combined with small trades (57-78 trades per run), can be just capturing the noise

<!-- ## Conclusion and recommended next step

The negative out-of-sample performance is explained by a genuine regime
shift in the V/MA relationship between the in-sample fitting period and the
out-of-sample trading period — most concretely, the OLS intercept (alpha)
moved from +22.07 to -5.06. The project's spread formula was deliberately
built to drop alpha on the assumption it was a constant that would wash out
in the z-score; that assumption held in-sample but broke down
out-of-sample. The tight STOP_LOSS_Z=3.5 threshold compounded this problem
significantly but is not the sole cause. -->

In the next step, I extend the Kalman filter to a 2D state
`[beta_t, alpha_t]`, tracking the intercept dynamically instead of holding
it fixed at its in-sample value — the option deliberately deferred in
Phase 3B, now justified by direct evidence that this specific simplification
is the likely root cause.