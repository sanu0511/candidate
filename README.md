# Trading Optimizer

This project implements a trading strategy optimizer that tests different stop-loss and take-profit levels to find the best Sharpe ratio.

## Project Structure

```
.
├── optimizer.py           # Main optimization function
├── sanity_check.py        # Script to test the optimizer on sample data
├── test_public.py         # Unit tests for the optimizer
├── requirements.txt       # Python package dependencies
├── README.md             # This file
├── data/
│   └── trades.csv        # Sample trading data
└── tests/
    └── test_public.py    # Public test cases
```

## Requirements

- Python 3.6+
- numpy
- pandas
- pytest

## Installation

```bash
pip install -r requirements.txt
```

## Running Tests

```bash
pytest tests/
```

## Running Sanity Check

```bash
python sanity_check.py
```

## How It Works

The `optimize()` function takes:
- `trades`: DataFrame with columns `pnl`, `mae` (Maximum Adverse Excursion), `mfe` (Maximum Favorable Excursion)
- `stop_losses`: List of stop-loss levels to test
- `take_profits`: List of take-profit levels to test
- `top_n`: Number of top results to return (default: 5)

It returns a list of configurations sorted by Sharpe ratio.
