import pandas as pd

import config
from KalmanFilter import AssetDataLoader, Strategy
from backtester import ExecutionEngine
from metrics import PerformanceVisualizer,split_validation_test

def run_config(data, in_sample, stop_loss_z, mode):

    config.STOP_LOSS_Z = stop_loss_z


    if mode =="static":
        strategy = Strategy(use_kalman=False)
    elif mode=="kalman_1d":
        strategy = Strategy(use_kalman=True, track_alpha = False, q_multiplier = 1e-9)

    elif mode == "kalman_2d":
        strategy = Strategy(use_kalman=True, track_alpha=True, q_beta = 1e-4, q_alpha = 0.05)

    else:
        raise ValueError(mode)

    strategy.fit(in_sample)

    engine = ExecutionEngine(initial_capital=100_000)
    equity_curve, trade_log, cost_summary, signal_history = engine.run(data, strategy)

    (val_equity, val_trades), _ = split_validation_test(equity_curve, trade_log)

    if len(val_equity) < 2 or len(val_trades)==0:
        return None
    viz = PerformanceVisualizer(val_equity, val_trades)
    net_pnl = val_equity.iloc[-1] - val_equity.iloc[0]

    return {
        "mode" : mode, 
        "stop_loss_z" : stop_loss_z, 
        "sharpe" :viz.sharpe_ratio(), 
        "max_drawdown": viz.max_drawdown(), 
        "win_rate": viz.win_rate(), 
        "profit_factor": viz.profit_factor(), 
        "num_trades": len(val_trades), 
        "net_pnl": net_pnl, 
    }

def main():
    loader = AssetDataLoader()
    data = loader.load()
    in_sample = loader.get_in_sample()

    stop_loss_values = [2.5, 3.5, 4.5, 6 ,8]

    modes = ["static","kalman_1d", "kalman_2d" ]

    results=[]

    for mode in modes:
        for stop_loss_z in stop_loss_values:

            result = run_config(data, in_sample, stop_loss_z, mode)
            if result is not None:
                results.append(result)

    results_df = pd.DataFrame(results).sort_values("sharpe", ascending=False)
    print(results_df.to_string(index=False))

    config.STOP_LOSS_Z = 3.5 # restore the default value after searching for the best strategy

if __name__ == "__main__":
    main()

 