# Portfolio Optimization App

This project was reorganized into a modular interactive application.

## Structure

- `projekt.py` - main entrypoint with an interactive menu
- `projekt_app/data_loader.py` - download and normalize market data
- `projekt_app/portfolio.py` - return calculation and Monte Carlo optimization
- `projekt_app/visualization.py` - plotting and charts

## Usage

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the app:
   ```bash
   python projekt.py
   ```
3. Use the menu to load data, analyze assets, run Monte Carlo optimization, and compare the portfolio to S&P 500.
