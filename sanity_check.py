import pandas as pd
from optimizer import optimize

trades = pd.read_csv("data/trades.csv")

stop_losses = [5, 10, 15]
take_profits = [10, 20, 30]

result = optimize(trades, stop_losses, take_profits, top_n=5)

for i in result:
    print(i)