1. Re-run Phase 2's ADF test on the out-of-sample spread alone (2022-2026) — does the relationship that was strongly cointegrated in-sample (p=0.0013) still hold, or has it broken down?
2. Try tracking a time-varying intercept — this is exactly the 2D Kalman state ([beta_t, alpha_t]) we deliberately simplified away in Phase 3B. If the intercept is genuinely drifting, this could directly fix the stop-loss problem by keeping the spread's baseline current.
3. Sanity-check STOP_LOSS_Z — 3.5 may simply be too tight for this pair's actual volatility regime, causing premature stop-outs during trending stretches.

Results:
1- 
For in-sample data: 
Hedge ratio (beta): 0.5531
Intercept (alpha):  22.0715
ADF statistic: -4.0133
ADF p-value:   0.0013
Theta (mean reversion coefficient): -0.0274
Half-life: 25.27 days
For out-of-sample data: 
Hedge ratio (beta): 0.6186
Intercept (alpha):  -5.0589
ADF statistic: -2.6093
ADF p-value:   0.0911
Theta (mean reversion coefficient): -0.0157
Half-life: 44.20 days

2- using higher values of STOP_LOSS_Z: 
using kalman filter, q_multiplier = 1e-9, (compounding is used):
and a STOP_LOSS_Z = 4.5 
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 76263.55
Net PnL: -23736.45
Costs : transaction :  10637.46, slippage: 6382.47, borrow: 3635.82
Total costs : 20655.75
GrossPnl (before costs) : -3080.70
Number of trades: 61
exit_reason
mean_reversion    57
stop_loss          4
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-05 2022-01-19   long  ... -0.481652  mean_reversion   425.653563
1 2022-02-08 2022-02-24  short  ... -0.055385  mean_reversion  2929.639515
2 2022-03-16 2022-04-07  short  ...  0.010388  mean_reversion -1114.153097
3 2022-04-13 2022-05-11   long  ...  0.170200  mean_reversion  -659.921415
4 2022-05-13 2022-05-23  short  ...  0.322285  mean_reversion  -277.167638

[5 rows x 7 columns]
Sharpe ratio:        -0.797
Sortino ratio:       -0.717
Max drawdown:        -28.00%
Max DD duration:     1076 trading days
Win rate:            49.18%
Profit factor:       0.457

Breakdown by exit reason:
   exit_reason  count  win_rate     avg_pnl      totl_pnl
mean_reversion     57  0.508772 -352.099429 -20069.667451
     stop_loss      4  0.250000 -916.695395  -3666.781581

using STOP_LOSS_Z = 5
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 76263.55
Net PnL: -23736.45
Costs : transaction :  10637.46, slippage: 6382.47, borrow: 3635.82
Total costs : 20655.75
GrossPnl (before costs) : -3080.70
Number of trades: 61
exit_reason
mean_reversion    57
stop_loss          4
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-05 2022-01-19   long  ... -0.481652  mean_reversion   425.653563
1 2022-02-08 2022-02-24  short  ... -0.055385  mean_reversion  2929.639515
2 2022-03-16 2022-04-07  short  ...  0.010388  mean_reversion -1114.153097
3 2022-04-13 2022-05-11   long  ...  0.170200  mean_reversion  -659.921415
4 2022-05-13 2022-05-23  short  ...  0.322285  mean_reversion  -277.167638

[5 rows x 7 columns]
Sharpe ratio:        -0.797
Sortino ratio:       -0.717
Max drawdown:        -28.00%
Max DD duration:     1076 trading days
Win rate:            49.18%
Profit factor:       0.457

Breakdown by exit reason:
   exit_reason  count  win_rate     avg_pnl      totl_pnl
mean_reversion     57  0.508772 -352.099429 -20069.667451
     stop_loss      4  0.250000 -916.695395  -3666.781581

for STOP_LOSS_Z =6
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 76439.10
Net PnL: -23560.90
Costs : transaction :  10335.68, slippage: 6201.41, borrow: 3667.23
Total costs : 20204.32
GrossPnl (before costs) : -3356.58
Number of trades: 59
exit_reason
mean_reversion    57
stop_loss          2
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-05 2022-01-19   long  ... -0.481652  mean_reversion   425.653563
1 2022-02-08 2022-02-24  short  ... -0.055385  mean_reversion  2929.639515
2 2022-03-16 2022-04-07  short  ...  0.010388  mean_reversion -1114.153097
3 2022-04-13 2022-05-11   long  ...  0.170200  mean_reversion  -659.921415
4 2022-05-13 2022-05-23  short  ...  0.322285  mean_reversion  -277.167638

[5 rows x 7 columns]
Sharpe ratio:        -0.787
Sortino ratio:       -0.709
Max drawdown:        -27.84%
Max DD duration:     1076 trading days
Win rate:            49.15%
Profit factor:       0.455

Breakdown by exit reason:
   exit_reason  count  win_rate      avg_pnl      totl_pnl
mean_reversion     57  0.508772  -339.674832 -19361.465447
     stop_loss      2  0.000000 -2099.715748  -4199.431496

for STOP_LOSS_Z=8
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 77758.59
Net PnL: -22241.41
Costs : transaction :  10024.62, slippage: 6014.77, borrow: 3677.63
Total costs : 19717.02
GrossPnl (before costs) : -2524.40
Number of trades: 57
exit_reason
mean_reversion    57
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-05 2022-01-19   long  ... -0.481652  mean_reversion   425.653563
1 2022-02-08 2022-02-24  short  ... -0.055385  mean_reversion  2929.639515
2 2022-03-16 2022-04-07  short  ...  0.010388  mean_reversion -1114.153097
3 2022-04-13 2022-05-11   long  ...  0.170200  mean_reversion  -659.921415
4 2022-05-13 2022-05-23  short  ...  0.322285  mean_reversion  -277.167638

[5 rows x 7 columns]
Sharpe ratio:        -0.728
Sortino ratio:       -0.661
Max drawdown:        -26.58%
Max DD duration:     1076 trading days
Win rate:            50.88%
Profit factor:       0.470

Breakdown by exit reason:
   exit_reason  count  win_rate     avg_pnl      totl_pnl
mean_reversion     57  0.508772 -390.200261 -22241.414898

Without using Kalman Filter: 
at STOP_LOSS_Z = 5:
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 76685.07
Net PnL: -23314.93
Costs : transaction :  10175.69, slippage: 6105.41, borrow: 3800.95
Total costs : 20082.05
GrossPnl (before costs) : -3232.88
Number of trades: 58
exit_reason
mean_reversion    54
stop_loss          4
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-04 2022-01-20   long  ... -0.147445  mean_reversion -1304.271897
1 2022-02-08 2022-02-16  short  ...  0.429253  mean_reversion  1169.974792
2 2022-03-16 2022-04-07  short  ...  0.113537  mean_reversion -1057.518805
3 2022-04-13 2022-05-11   long  ... -0.039389  mean_reversion  -549.417618
4 2022-06-17 2022-07-19  short  ...  0.460041  mean_reversion -4034.635485

[5 rows x 7 columns]
Sharpe ratio:        -0.760
Sortino ratio:       -0.705
Max drawdown:        -23.68%
Max DD duration:     1095 trading days
Win rate:            48.28%
Profit factor:       0.451

Breakdown by exit reason:
   exit_reason  count  win_rate     avg_pnl      totl_pnl
mean_reversion     54      0.50 -368.567033 -19902.619773
     stop_loss      4      0.25 -734.457972  -2937.831887

at STOP_LOSS_Z = 10
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 78220.79
Net PnL: -21779.21
Costs : transaction :  9556.22, slippage: 5733.73, borrow: 3845.90
Total costs : 19135.85
GrossPnl (before costs) : -2643.35
Number of trades: 54
exit_reason
mean_reversion    54
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-04 2022-01-20   long  ... -0.147445  mean_reversion -1304.271897
1 2022-02-08 2022-02-16  short  ...  0.429253  mean_reversion  1169.974792
2 2022-03-16 2022-04-07  short  ...  0.113537  mean_reversion -1057.518805
3 2022-04-13 2022-05-11   long  ... -0.039389  mean_reversion  -549.417618
4 2022-06-17 2022-07-19  short  ...  0.460041  mean_reversion -4034.635485

[5 rows x 7 columns]
Sharpe ratio:        -0.692
Sortino ratio:       -0.648
Max drawdown:        -22.15%
Max DD duration:     1095 trading days
Win rate:            50.00%
Profit factor:       0.464

Breakdown by exit reason:
   exit_reason  count  win_rate     avg_pnl      totl_pnl
mean_reversion     54       0.5 -394.356051 -21295.226754
