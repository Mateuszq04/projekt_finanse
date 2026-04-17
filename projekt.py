import sys
from datetime import date, timedelta

from projekt_app.data_loader import fetch_market_data, rename_ticker_columns
from projekt_app.portfolio import PortfolioAnalyzer
from projekt_app.visualization import Plotter


DEFAULT_START_DATE = "2022-01-01"
DEFAULT_END_DATE = (date.today() - timedelta(days=30)).isoformat()
DEFAULT_TICKERS = ["NVDA", "MSFT", "PKN.WA", "BTC-USD", "GC=F", "^GSPC"]


class PortfolioCLI:
    def __init__(self):
        self.tickers = DEFAULT_TICKERS.copy()
        self.start_date = DEFAULT_START_DATE
        self.end_date = DEFAULT_END_DATE
        self.price_data = None
        self.analysis = None

    def start(self):
        self.print_header()
        while True:
            self.print_menu()
            choice = input("Wybierz opcję (1-7): ").strip()
            if choice == "1":
                self.configure_parameters()
            elif choice == "2":
                self.load_market_data()
            elif choice == "3":
                self.show_asset_summary()
            elif choice == "4":
                self.show_correlation()
            elif choice == "5":
                self.run_optimization()
            elif choice == "6":
                self.show_performance_menu()
            elif choice == "7":
                print("Koniec działania aplikacji.")
                return
            else:
                print("Nieprawidłowy wybór. Spróbuj ponownie.")

    def print_header(self):
        print("\n=== Portfolio Optimization App ===")
        print("Interactive menu for market data analysis and Monte Carlo optimization.")
        print("Dependencies: pandas, numpy, yfinance, matplotlib, seaborn")

    def print_menu(self):
        print("\n1) Configure tickers and dates")
        print("2) Load market data")
        print("3) Show asset statistics")
        print("4) Display correlation heatmap")
        print("5) Run Monte Carlo optimization")
        print("6) Compare portfolio performance")
        print("7) Exit")

    def configure_parameters(self):
        user_input = input("Wprowadź tickery rozdzielone przecinkami (lub ENTER dla domyślnych): ").strip()
        if user_input:
            self.tickers = [ticker.strip() for ticker in user_input.split(",") if ticker.strip()]
        date_input = input(f"Data początkowa [{self.start_date}]: ").strip()
        if date_input:
            self.start_date = date_input
        date_input = input(f"Data końcowa [{self.end_date}]: ").strip()
        if date_input:
            self.end_date = date_input
        print(f"Ustawiono tickery: {self.tickers}")
        print(f"Okres: {self.start_date} do {self.end_date}")

    def load_market_data(self):
        try:
            price_data = fetch_market_data(self.tickers, self.start_date, self.end_date)
            self.price_data = rename_ticker_columns(price_data)
            self.analysis = PortfolioAnalyzer(self.price_data)
            print("Dane zostały załadowane poprawnie.")
        except Exception as exc:
            print(f"Błąd pobierania danych: {exc}")
            self.price_data = None
            self.analysis = None

    def ensure_data_loaded(self):
        if self.analysis is None:
            print("Najpierw załaduj dane (opcja 2).")
            return False
        return True

    def show_asset_summary(self):
        if not self.ensure_data_loaded():
            return
        summary = self.analysis.compute_asset_statistics()
        print("\nAsset statistics:")
        print(summary.to_string(float_format="{:.4f}".format))

    def show_correlation(self):
        if not self.ensure_data_loaded():
            return
        Plotter.show_correlation_matrix(self.analysis.returns, title="Macierz korelacji aktywów")

    def show_performance_menu(self):
        if not self.ensure_data_loaded():
            return
        print("\n1) Compare optimal portfolio vs S&P 500")
        print("2) Compare all portfolio components vs S&P 500")
        print("3) Back")
        choice = input("Wybierz opcję (1-3): ").strip()
        if choice == "1":
            self.compare_optimal_vs_benchmark()
        elif choice == "2":
            self.compare_components_vs_benchmark()
        elif choice == "3":
            return
        else:
            print("Nieprawidłowy wybór. Spróbuj ponownie.")

    def compare_optimal_vs_benchmark(self):
        if self.analysis.optimization_result is None:
            print("Najpierw uruchom optymalizację (opcja 5).")
            return
        optimal_path = self.analysis.best_portfolio_growth()
        cumulative_returns = self.analysis.portfolio_growth()
        if "S&P500" not in cumulative_returns.columns:
            print("Dane nie zawierają S&P 500 do porównania.")
            return
        Plotter.compare_portfolio_with_benchmark(optimal_path, cumulative_returns["S&P500"], title="Optymalny portfel vs S&P 500")

    def compare_components_vs_benchmark(self):
        cumulative_returns = self.analysis.portfolio_growth()
        if "S&P500" not in cumulative_returns.columns:
            print("Dane nie zawierają S&P 500 do porównania.")
            return
        Plotter.draw_cumulative_returns(cumulative_returns, title="All portfolio components vs S&P 500")

    def run_optimization(self):
        if not self.ensure_data_loaded():
            return
        result = self.analysis.generate_random_portfolios(num_portfolios=5000)
        print("\nMonte Carlo optimization complete")
        print(f"Expected return: {result['return']:.4f}")
        print(f"Volatility: {result['volatility']:.4f}")
        print(f"Sharpe ratio: {result['sharpe']:.4f}")

        asset_names = self.analysis.get_asset_labels()
        print("Optimal weights:")
        for name, weight in zip(asset_names, result["weights"]):
            print(f"- {name}: {weight:.2%}")
        Plotter.plot_efficient_frontier(result, title="Efektywna granica portfela")


def main():
    app = PortfolioCLI()
    app.start()


if __name__ == "__main__":
    main()
