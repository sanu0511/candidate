import numpy as np


def optimize(trades, stop_losses, take_profits, top_n=5):
    results = []

    for sl in stop_losses:
        for tp in take_profits:
            adjusted_pnls = []
            stopped_out = 0
            took_profit = 0

            for _, row in trades.iterrows():
                pnl = row["pnl"]
                mae = row["mae"]
                mfe = row["mfe"]

                if mae >= sl:
                    adjusted_pnls.append(-sl)
                    stopped_out += 1

                elif mfe >= tp:
                    adjusted_pnls.append(tp)
                    took_profit += 1

                else:
                    adjusted_pnls.append(pnl)

            total_pnl = float(np.sum(adjusted_pnls))

            std = np.std(adjusted_pnls)

            if std == 0:
                sharpe = 0.0
            else:
                sharpe = float(np.mean(adjusted_pnls) / std)

            data = {
                "stop_loss": float(sl),
                "take_profit": float(tp),
                "sharpe": sharpe,
                "total_pnl": total_pnl,
                "stopped_out": stopped_out,
                "took_profit": took_profit,
            }

            results.append(data)

    results.sort(
        key=lambda x: (
            -x["sharpe"],
            -x["total_pnl"],
            x["stop_loss"],
            x["take_profit"],
        )
    )

    return results[:top_n]