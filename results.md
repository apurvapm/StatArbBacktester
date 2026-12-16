A. Using capital_per_trade = initial_trade : 

1. q_multiplier = 1e-9:
    [Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
    Start: 100000.00, End: 66064.18
    Net PnL: -33935.82
    Costs : transaction :  14174.68, slippage: 8504.81, borrow: 3862.80
    Total costs : 26542.29
    GrossPnl (before costs) : -7393.53
    Number of trades: 74
    exit_reason
    mean_reversion    57
    stop_loss         17
    Name: count, dtype: int64
    entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
    0 2022-01-05 2022-01-19   long  ... -0.481652  mean_reversion   425.653563
    1 2022-02-08 2022-02-24  short  ... -0.055385  mean_reversion  2917.222255
    2 2022-03-16 2022-03-21  short  ...  3.740432       stop_loss -2538.132009
    3 2022-03-22 2022-04-07  short  ...  0.010388  mean_reversion   789.238715
    4 2022-04-13 2022-04-14   long  ... -4.018859       stop_loss -1230.654376

    [5 rows x 7 columns]

2. q_multipier = 1e-10: 
    [Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
    Start: 100000.00, End: 62985.22
    Net PnL: -37014.78
    Costs : transaction :  14068.91, slippage: 8441.34, borrow: 4043.05
    Total costs : 26553.30
    GrossPnl (before costs) : -10461.48
    Number of trades: 73
    exit_reason
    mean_reversion    56
    stop_loss         17
    Name: count, dtype: int64
    entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
    0 2022-01-04 2022-01-20   long  ... -0.047106  mean_reversion -1304.046920
    1 2022-02-08 2022-02-16  short  ...  0.488574  mean_reversion  1176.646341
    2 2022-03-16 2022-03-21  short  ...  3.751268       stop_loss -2537.365480
    3 2022-03-22 2022-04-07  short  ...  0.098536  mean_reversion   789.129052
    4 2022-04-13 2022-04-14   long  ... -4.058873       stop_loss -1235.709938

    [5 rows x 7 columns]

3. Using q_multipier = 1e-11:
    [Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
    Start: 100000.00, End: 70289.55
    Net PnL: -29710.45
    Costs : transaction :  13865.20, slippage: 8319.12, borrow: 4044.64
    Total costs : 26228.96
    GrossPnl (before costs) : -3481.49
    Number of trades: 72
    exit_reason
    mean_reversion    54
    stop_loss         18
    Name: count, dtype: int64
    entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
    0 2022-01-04 2022-01-20   long  ... -0.100841  mean_reversion -1304.654010
    1 2022-02-08 2022-02-16  short  ...  0.460074  mean_reversion  1180.807894
    2 2022-03-16 2022-03-21  short  ...  3.751158       stop_loss -2537.072561
    3 2022-03-22 2022-04-07  short  ...  0.110218  mean_reversion   789.085338
    4 2022-04-13 2022-04-14   long  ... -4.073071       stop_loss -1238.157445

    [5 rows x 7 columns]

4. Without using Kalman Filter :
    [Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
    Start: 100000.00, End: 71178.25
    Net PnL: -28821.75
    Costs : transaction :  13516.29, slippage: 8109.77, borrow: 4052.21
    Total costs : 25678.27
    GrossPnl (before costs) : -3143.48
    Number of trades: 70
    exit_reason
    mean_reversion    52
    stop_loss         18
    Name: count, dtype: int64
    entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
    0 2022-01-04 2022-01-20   long  ... -0.147445  mean_reversion -1304.271897
    1 2022-02-08 2022-02-16  short  ...  0.429253  mean_reversion  1185.436102
    2 2022-03-16 2022-03-21  short  ...  3.747288       stop_loss -2536.751756
    3 2022-03-22 2022-04-07  short  ...  0.113537  mean_reversion   789.036755
    4 2022-04-13 2022-04-14   long  ... -4.089553       stop_loss -1241.063380

    [5 rows x 7 columns]

B . After doing removing capital_per_trade = initial_capital and doing target_shares_a = cash_before_entry /exec_price_a:

1. Using q_multipier = 1e-9 : 
    [Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
    Start: 100000.00, End: 70606.71
    Net PnL: -29393.29
    Costs : transaction :  12450.77, slippage: 7470.46, borrow: 3378.34
    Total costs : 23299.58
    GrossPnl (before costs) : -6093.71
    Number of trades: 74
    exit_reason
    mean_reversion    57
    stop_loss         17
    Name: count, dtype: int64
    entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
    0 2022-01-05 2022-01-19   long  ... -0.481652  mean_reversion   425.653563
    1 2022-02-08 2022-02-24  short  ... -0.055385  mean_reversion  2929.639515
    2 2022-03-16 2022-03-21  short  ...  3.740432       stop_loss -2623.293777
    3 2022-03-22 2022-04-07  short  ...  0.010388  mean_reversion   795.015937
    4 2022-04-13 2022-04-14   long  ... -4.018859       stop_loss -1249.446656

[5 rows x 7 columns]

    [5 rows x 7 columns]

2. using q_multipier = 1e-10
    [Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
    Start: 100000.00, End: 68446.35
    Net PnL: -31553.65
    Costs : transaction :  12054.80, slippage: 7232.88, borrow: 3442.47
    Total costs : 22730.15
    GrossPnl (before costs) : -8823.50
    Number of trades: 73
    exit_reason
    mean_reversion    56
    stop_loss         17
    Name: count, dtype: int64
    entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
    0 2022-01-04 2022-01-20   long  ... -0.047106  mean_reversion -1304.046920
    1 2022-02-08 2022-02-16  short  ...  0.488574  mean_reversion  1161.302320
    2 2022-03-16 2022-03-21  short  ...  3.751268       stop_loss -2533.743528
    3 2022-03-22 2022-04-07  short  ...  0.098536  mean_reversion   768.008106
    4 2022-04-13 2022-04-14   long  ... -4.058873       stop_loss -1212.126661

    [5 rows x 7 columns]

3. using q_multipier = 1e-11
    [Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
    Start: 100000.00, End: 73694.72
    Net PnL: -26305.28
    Costs : transaction :  12279.95, slippage: 7367.97, borrow: 3554.54
    Total costs : 23202.47
    GrossPnl (before costs) : -3102.81
    Number of trades: 72
    exit_reason
    mean_reversion    54
    stop_loss         18
    Name: count, dtype: int64
    entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
    0 2022-01-04 2022-01-20   long  ... -0.100841  mean_reversion -1304.654010
    1 2022-02-08 2022-02-16  short  ...  0.460074  mean_reversion  1165.402436
    2 2022-03-16 2022-03-21  short  ...  3.751158       stop_loss -2533.539647
    3 2022-03-22 2022-04-07  short  ...  0.110218  mean_reversion   767.994734
    4 2022-04-13 2022-04-14   long  ... -4.073071       stop_loss -1214.573065

    [5 rows x 7 columns]

4. Without using Kalman Filter 
    apurva@Apurvas-MacBook-Pro ~/CP/StatArbBackTester $ python3 backtester.py
    [Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
    Start: 100000.00, End: 74341.33
    Net PnL: -25658.67
    Costs : transaction :  11911.91, slippage: 7147.14, borrow: 3544.06
    Total costs : 22603.11
    GrossPnl (before costs) : -3055.56
    Number of trades: 70
    exit_reason
    mean_reversion    52
    stop_loss         18
    Name: count, dtype: int64
    entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
    0 2022-01-04 2022-01-20   long  ... -0.147445  mean_reversion -1304.271897
    1 2022-02-08 2022-02-16  short  ...  0.429253  mean_reversion  1169.974792
    2 2022-03-16 2022-03-21  short  ...  3.747288       stop_loss -2533.344972
    3 2022-03-22 2022-04-07  short  ...  0.113537  mean_reversion   767.988078
    4 2022-04-13 2022-04-14   long  ... -4.089553       stop_loss -1217.487470

    [5 rows x 7 columns]

┌──────────┬─────────────┬────────┬─────────┬─────────┬─────────┬────────┐
│  Config  │   Sizing    │  End   │ Net P&L │ Total   │ Gross   │ Trades │
│          │             │        │         │  Costs  │   P&L   │        │
├──────────┼─────────────┼────────┼─────────┼─────────┼─────────┼────────┤
│ Kalman   │ Fixed       │ 66,064 │ -33,936 │ 26,542  │ -7,394  │ 74     │
│ Q=1e-9   │             │        │         │         │         │        │
├──────────┼─────────────┼────────┼─────────┼─────────┼─────────┼────────┤
│ Kalman   │ Fixed       │ 62,985 │ -37,015 │ 26,553  │ -10,461 │ 73     │
│ Q=1e-10  │             │        │         │         │         │        │
├──────────┼─────────────┼────────┼─────────┼─────────┼─────────┼────────┤
│ Kalman   │ Fixed       │ 70,290 │ -29,710 │ 26,229  │ -3,481  │ 72     │
│ Q=1e-11  │             │        │         │         │         │        │
├──────────┼─────────────┼────────┼─────────┼─────────┼─────────┼────────┤
│ Static   │ Fixed       │ 71,178 │ -28,822 │ 25,678  │ -3,143  │ 70     │
│ beta     │             │        │         │         │         │        │
├──────────┼─────────────┼────────┼─────────┼─────────┼─────────┼────────┤
│ Kalman   │ Compounding │ 70,607 │ -29,393 │ 23,300  │ -6,094  │ 74     │
│ Q=1e-9   │             │        │         │         │         │        │
├──────────┼─────────────┼────────┼─────────┼─────────┼─────────┼────────┤
│ Kalman   │ Compounding │ 68,446 │ -31,554 │ 22,730  │ -8,824  │ 73     │
│ Q=1e-10  │             │        │         │         │         │        │
├──────────┼─────────────┼────────┼─────────┼─────────┼─────────┼────────┤
│ Kalman   │ Compounding │ 73,695 │ -26,305 │ 23,202  │ -3,103  │ 72     │
│ Q=1e-11  │             │        │         │         │         │        │
├──────────┼─────────────┼────────┼─────────┼─────────┼─────────┼────────┤
│ Static   │ Compounding │ 74,341 │ -25,659 │ 22,603  │ -3,056  │ 70     │
│ beta     │             │        │         │         │         │        │
└──────────┴─────────────┴────────┴─────────┴─────────┴─────────┴────────┘

(with using Kalman filter, compounding):
at q_multiplier= 1e-8
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 58723.48
Net PnL: -41276.52
Costs : transaction :  11490.18, slippage: 6894.11, borrow: 2894.75
Total costs : 21279.04
GrossPnl (before costs) : -19997.48
Number of trades: 78
exit_reason
mean_reversion    59
stop_loss         19
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-05 2022-01-19   long  ... -0.075695  mean_reversion   377.947710
1 2022-01-31 2022-02-16  short  ...  0.439389  mean_reversion -2575.604347
2 2022-03-16 2022-03-21  short  ...  3.857872       stop_loss -2483.914821
3 2022-03-22 2022-03-31  short  ...  0.225581  mean_reversion    68.341707
4 2022-04-13 2022-04-14   long  ... -3.708526       stop_loss -1170.307678

[5 rows x 7 columns]
Sharpe ratio:        -1.617
Sortino ratio:       -1.413
Max drawdown:        -42.87%
Max DD duration:     1122 trading days
Win rate:            39.74%
Profit factor:       0.257

Breakdown by exit reason:
   exit_reason  count  win_rate      avg_pnl      totl_pnl
mean_reversion     59  0.491525  -286.013529 -16874.798197
     stop_loss     19  0.105263 -1284.300966 -24401.718352


at q_multiplier= 1e-7: 
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 65420.29
Net PnL: -34579.71
Costs : transaction :  11289.19, slippage: 6773.51, borrow: 2301.00
Total costs : 20363.70
GrossPnl (before costs) : -14216.01
Number of trades: 75
exit_reason
mean_reversion    64
stop_loss         11
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-04 2022-01-19   long  ...  0.431410  mean_reversion  -418.058909
1 2022-01-31 2022-02-15  short  ...  0.290536  mean_reversion -2409.294358
2 2022-02-25 2022-03-02   long  ...  0.036626  mean_reversion   852.032706
3 2022-03-16 2022-03-21  short  ...  3.600450       stop_loss -2489.497874
4 2022-03-22 2022-03-30  short  ... -0.016833  mean_reversion   293.419166

[5 rows x 7 columns]
Sharpe ratio:        -1.473
Sortino ratio:       -1.129
Max drawdown:        -35.49%
Max DD duration:     1125 trading days
Win rate:            44.00%
Profit factor:       0.268

Breakdown by exit reason:
   exit_reason  count  win_rate      avg_pnl      totl_pnl
mean_reversion     64  0.484375  -317.794959 -20338.877389
     stop_loss     11  0.181818 -1294.621337 -14240.834707

at q_multiplier= 1e-6,
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 74664.70
Net PnL: -25335.30
Costs : transaction :  11865.77, slippage: 7119.46, borrow: 1392.68
Total costs : 20377.91
GrossPnl (before costs) : -4957.40
Number of trades: 71
exit_reason
mean_reversion    67
stop_loss          4
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-04 2022-01-07   long  ... -0.290858  mean_reversion -1523.088053
1 2022-01-11 2022-01-12   long  ... -0.450059  mean_reversion    55.936435
2 2022-01-20 2022-01-24  short  ... -1.262842  mean_reversion  1917.704487
3 2022-01-26 2022-01-28  short  ...  0.191197  mean_reversion -1487.133366
4 2022-01-31 2022-02-01  short  ...  0.047922  mean_reversion -1709.063851

[5 rows x 7 columns]
Sharpe ratio:        -1.264
Sortino ratio:       -0.757
Max drawdown:        -26.55%
Max DD duration:     1108 trading days
Win rate:            42.25%
Profit factor:       0.345

Breakdown by exit reason:
   exit_reason  count  win_rate      avg_pnl      totl_pnl
mean_reversion     67   0.41791  -312.720526 -20952.275243
     stop_loss      4   0.50000 -1095.757262  -4383.029049

at q_multiplier= 1e-5
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 90729.97
Net PnL: -9270.03
Costs : transaction :  13527.61, slippage: 8116.57, borrow: 989.33
Total costs : 22633.51
GrossPnl (before costs) : 13363.48
Number of trades: 72
exit_reason
mean_reversion    67
stop_loss          5
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-19 2022-01-21  short  ... -0.259316  mean_reversion  2386.533826
1 2022-01-24 2022-01-26   long  ...  3.076485  mean_reversion  2966.332183
2 2022-02-25 2022-02-28   long  ...  0.447280  mean_reversion   268.159728
3 2022-03-16 2022-03-23  short  ... -0.385044  mean_reversion -2443.364150
4 2022-04-14 2022-04-19   long  ...  0.093031  mean_reversion  -507.017157

[5 rows x 7 columns]
Sharpe ratio:        -0.509
Sortino ratio:       -0.299
Max drawdown:        -15.07%
Max DD duration:     1076 trading days
Win rate:            45.83%
Profit factor:       0.678

Breakdown by exit reason:
   exit_reason  count  win_rate     avg_pnl      totl_pnl
mean_reversion     67  0.432836 -158.419065 -10614.077346
     stop_loss      5  0.800000  268.810427   1344.052133

q_multiplier= 1e-4
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 89316.55
Net PnL: -10683.45
Costs : transaction :  12216.35, slippage: 7329.81, borrow: 685.23
Total costs : 20231.39
GrossPnl (before costs) : 9547.94
Number of trades: 66
exit_reason
mean_reversion    63
stop_loss          3
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-19 2022-01-21  short  ... -0.876368  mean_reversion  2379.660748
1 2022-01-24 2022-01-25   long  ... -0.491066  mean_reversion  2552.120871
2 2022-01-26 2022-01-28  short  ... -1.135402  mean_reversion -1453.275685
3 2022-03-16 2022-03-17  short  ...  0.393356  mean_reversion  -624.307766
4 2022-03-21 2022-03-22  short  ...  0.231733  mean_reversion    49.314950

[5 rows x 7 columns]
Sharpe ratio:        -0.629
Sortino ratio:       -0.317
Max drawdown:        -16.86%
Max DD duration:     1108 trading days
Win rate:            40.91%
Profit factor:       0.567

Breakdown by exit reason:
   exit_reason  count  win_rate     avg_pnl      totl_pnl
mean_reversion     63  0.380952 -181.745080 -11449.940020
     stop_loss      3  1.000000  255.496035    766.488106

at q_multiplier= 1e-3:
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 92101.11
Net PnL: -7898.89
Costs : transaction :  12133.77, slippage: 7280.26, borrow: 637.80
Total costs : 20051.82
GrossPnl (before costs) : 12152.93
Number of trades: 65
exit_reason
mean_reversion    62
stop_loss          3
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-19 2022-01-21  short  ... -0.968337  mean_reversion  2377.779130
1 2022-01-26 2022-01-27  short  ...  0.459304  mean_reversion  1085.886763
2 2022-03-16 2022-03-17  short  ...  0.259254  mean_reversion  -623.911174
3 2022-03-21 2022-03-22  short  ...  0.083050  mean_reversion    50.420446
4 2022-04-14 2022-04-19   long  ...  0.760404  mean_reversion  -492.738094

[5 rows x 7 columns]
Sharpe ratio:        -0.634
Sortino ratio:       -0.431
Max drawdown:        -11.63%
Max DD duration:     1076 trading days
Win rate:            43.08%
Profit factor:       0.601

Breakdown by exit reason:
   exit_reason  count  win_rate     avg_pnl     totl_pnl
mean_reversion     62  0.403226 -139.915408 -8674.755286
     stop_loss      3  1.000000  258.621862   775.865586

at q_multiplier= 1e-2:
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 92102.59
Net PnL: -7897.41
Costs : transaction :  12133.92, slippage: 7280.35, borrow: 637.78
Total costs : 20052.06
GrossPnl (before costs) : 12154.65
Number of trades: 65
exit_reason
mean_reversion    62
stop_loss          3
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-19 2022-01-21  short  ... -0.977618  mean_reversion  2377.556704
1 2022-01-26 2022-01-27  short  ...  0.436665  mean_reversion  1086.239188
2 2022-03-16 2022-03-17  short  ...  0.243917  mean_reversion  -623.877465
3 2022-03-21 2022-03-22  short  ...  0.065668  mean_reversion    50.548333
4 2022-04-14 2022-04-19   long  ...  0.769194  mean_reversion  -492.521548

[5 rows x 7 columns]
Sharpe ratio:        -0.634
Sortino ratio:       -0.431
Max drawdown:        -11.63%
Max DD duration:     1076 trading days
Win rate:            43.08%
Profit factor:       0.601

Breakdown by exit reason:
   exit_reason  count  win_rate     avg_pnl     totl_pnl
mean_reversion     62  0.403226 -139.889879 -8673.172480
     stop_loss      3  1.000000  258.589088   775.767264

q_multiplier= 1e-1
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 92102.75
Net PnL: -7897.25
Costs : transaction :  12133.94, slippage: 7280.36, borrow: 637.77
Total costs : 20052.08
GrossPnl (before costs) : 12154.82
Number of trades: 65
exit_reason
mean_reversion    62
stop_loss          3
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-19 2022-01-21  short  ... -0.978545  mean_reversion  2377.534052
1 2022-01-26 2022-01-27  short  ...  0.434357  mean_reversion  1086.275113
2 2022-03-16 2022-03-17  short  ...  0.242361  mean_reversion  -623.874053
3 2022-03-21 2022-03-22  short  ...  0.063899  mean_reversion    50.561322
4 2022-04-14 2022-04-19   long  ...  0.770075  mean_reversion  -492.499677

[5 rows x 7 columns]
Sharpe ratio:        -0.634
Sortino ratio:       -0.431
Max drawdown:        -11.63%
Max DD duration:     1076 trading days
Win rate:            43.08%
Profit factor:       0.601

Breakdown by exit reason:
   exit_reason  count  win_rate    avg_pnl     totl_pnl
mean_reversion     62  0.403226 -139.88729 -8673.011974
     stop_loss      3  1.000000  258.58577   775.757309

at q_multipier = 1
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 92102.76
Net PnL: -7897.24
Costs : transaction :  12133.94, slippage: 7280.37, borrow: 637.77
Total costs : 20052.08
GrossPnl (before costs) : 12154.84
Number of trades: 65
exit_reason
mean_reversion    62
stop_loss          3
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-19 2022-01-21  short  ... -0.978638  mean_reversion  2377.531783
1 2022-01-26 2022-01-27  short  ...  0.434125  mean_reversion  1086.278712
2 2022-03-16 2022-03-17  short  ...  0.242206  mean_reversion  -623.873711
3 2022-03-21 2022-03-22  short  ...  0.063722  mean_reversion    50.562623
4 2022-04-14 2022-04-19   long  ...  0.770163  mean_reversion  -492.497487

[5 rows x 7 columns]
Sharpe ratio:        -0.634
Sortino ratio:       -0.431
Max drawdown:        -11.63%
Max DD duration:     1076 trading days
Win rate:            43.08%
Profit factor:       0.601

Breakdown by exit reason:
   exit_reason  count  win_rate     avg_pnl     totl_pnl
mean_reversion     62  0.403226 -139.887031 -8672.995900
     stop_loss      3  1.000000  258.585437   775.756312

at q_multipier=10
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 92102.76
Net PnL: -7897.24
Costs : transaction :  12133.94, slippage: 7280.37, borrow: 637.77
Total costs : 20052.08
GrossPnl (before costs) : 12154.84
Number of trades: 65
exit_reason
mean_reversion    62
stop_loss          3
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-19 2022-01-21  short  ... -0.978647  mean_reversion  2377.531556
1 2022-01-26 2022-01-27  short  ...  0.434102  mean_reversion  1086.279072
2 2022-03-16 2022-03-17  short  ...  0.242190  mean_reversion  -623.873677
3 2022-03-21 2022-03-22  short  ...  0.063704  mean_reversion    50.562753
4 2022-04-14 2022-04-19   long  ...  0.770172  mean_reversion  -492.497268

[5 rows x 7 columns]
Sharpe ratio:        -0.634
Sortino ratio:       -0.431
Max drawdown:        -11.63%
Max DD duration:     1076 trading days
Win rate:            43.08%
Profit factor:       0.601

Breakdown by exit reason:
   exit_reason  count  win_rate     avg_pnl     totl_pnl
mean_reversion     62  0.403226 -139.887005 -8672.994293
     stop_loss      3  1.000000  258.585404   775.756212

at q_multipier=100

[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 92102.76
Net PnL: -7897.24
Costs : transaction :  12133.94, slippage: 7280.37, borrow: 637.77
Total costs : 20052.08
GrossPnl (before costs) : 12154.84
Number of trades: 65
exit_reason
mean_reversion    62
stop_loss          3
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-19 2022-01-21  short  ... -0.978648  mean_reversion  2377.531533
1 2022-01-26 2022-01-27  short  ...  0.434100  mean_reversion  1086.279108
2 2022-03-16 2022-03-17  short  ...  0.242189  mean_reversion  -623.873674
3 2022-03-21 2022-03-22  short  ...  0.063703  mean_reversion    50.562766
4 2022-04-14 2022-04-19   long  ...  0.770173  mean_reversion  -492.497246

[5 rows x 7 columns]
Sharpe ratio:        -0.634
Sortino ratio:       -0.431
Max drawdown:        -11.63%
Max DD duration:     1076 trading days
Win rate:            43.08%
Profit factor:       0.601

Breakdown by exit reason:
   exit_reason  count  win_rate     avg_pnl     totl_pnl
mean_reversion     62  0.403226 -139.887002 -8672.994132
     stop_loss      3  1.000000  258.585401   775.756202

at q_multipier=1000
[Strategy.fit] ADF p-value=0.0013, half-life  = 25.27 days
Start: 100000.00, End: 92102.76
Net PnL: -7897.24
Costs : transaction :  12133.94, slippage: 7280.37, borrow: 637.77
Total costs : 20052.08
GrossPnl (before costs) : 12154.84
Number of trades: 65
exit_reason
mean_reversion    62
stop_loss          3
Name: count, dtype: int64
  entry_date  exit_date   side  ...    exit_z     exit_reason          pnl
0 2022-01-19 2022-01-21  short  ... -0.978650  mean_reversion  2377.531531
1 2022-01-26 2022-01-27  short  ...  0.434099  mean_reversion  1086.279112
2 2022-03-16 2022-03-17  short  ...  0.242189  mean_reversion  -623.873674
3 2022-03-21 2022-03-22  short  ...  0.063703  mean_reversion    50.562767
4 2022-04-14 2022-04-19   long  ...  0.770172  mean_reversion  -492.497244

[5 rows x 7 columns]
Sharpe ratio:        -0.634
Sortino ratio:       -0.431
Max drawdown:        -11.63%
Max DD duration:     1076 trading days
Win rate:            43.08%
Profit factor:       0.601

Breakdown by exit reason:
   exit_reason  count  win_rate     avg_pnl     totl_pnl
mean_reversion     62  0.403226 -139.887002 -8672.994116
     stop_loss      3  1.000000  258.585400   775.756201
