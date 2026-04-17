# Projekt Finanse

This is a student project for portfolio analysis and optimization.
It lets me load stock data, compare assets, and test different portfolio options using Monte Carlo simulations.

## What it does

- Loads market data and prepares it for analysis
- Computes returns and portfolio statistics
- Runs Monte Carlo simulations to find good risk/reward combinations
- Shows charts to compare portfolios with the S&P 500

## Why it’s useful

I built this to practice Python, data handling, and basic finance concepts while having something I can show in my CV.
It's not a polished trading system, but it demonstrates how I can work with data, do simple optimization, and make results easy to understand.

## How to try it

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the app:
   ```bash
   python projekt.py
   ```
3. Follow the menu options to load data, analyze assets, run the Monte Carlo process, and view charts.

## Project layout

- `projekt.py` – main script with a menu
- `projekt_app/data_loader.py` – data loading and normalization
- `projekt_app/portfolio.py` – portfolio math and Monte Carlo simulation
- `projekt_app/visualization.py` – charts and result display
