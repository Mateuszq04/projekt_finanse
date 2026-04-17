import numpy as np
import pandas as pd


class PortfolioAnalyzer:
    def __init__(self, price_data: pd.DataFrame):
        self.price_data = price_data.copy()
        self.returns = self.compute_daily_returns()
        self.optimization_result = None

    def compute_daily_returns(self) -> pd.DataFrame:
        return self.price_data.pct_change().dropna()

    def compute_asset_statistics(self) -> pd.DataFrame:
        annual_return = self.returns.mean() * 252
        annual_volatility = self.returns.std() * np.sqrt(252)
        summary = pd.DataFrame(
            {"Annual Return": annual_return, "Annual Volatility": annual_volatility}
        )
        summary["Sharpe Ratio"] = summary["Annual Return"] / summary["Annual Volatility"]
        return summary.sort_values(by="Sharpe Ratio", ascending=False)

    def generate_random_portfolios(self, num_portfolios=5000, random_seed=42):
        rng = np.random.default_rng(random_seed)
        n_assets = self.returns.shape[1]
        all_weights = np.zeros((num_portfolios, n_assets))
        expected_returns = np.zeros(num_portfolios)
        volatilities = np.zeros(num_portfolios)
        sharpes = np.zeros(num_portfolios)

        mean_returns = self.returns.mean()
        cov_matrix = self.returns.cov() * 252

        for i in range(num_portfolios):
            weights = rng.random(n_assets)
            weights /= np.sum(weights)
            all_weights[i, :] = weights
            expected_returns[i] = np.sum(mean_returns * weights) * 252
            volatilities[i] = np.sqrt(weights.T @ cov_matrix @ weights)
            sharpes[i] = expected_returns[i] / volatilities[i]

        best_idx = sharpes.argmax()
        best_weights = all_weights[best_idx, :]

        self.optimization_result = {
            "weights": best_weights,
            "return": expected_returns[best_idx],
            "volatility": volatilities[best_idx],
            "sharpe": sharpes[best_idx],
            "all_returns": expected_returns,
            "all_volatility": volatilities,
            "all_sharpe": sharpes,
        }
        return self.optimization_result

    def compute_portfolio_returns(self, weights: np.ndarray) -> pd.Series:
        return (self.returns * weights).sum(axis=1)

    def portfolio_growth(self) -> pd.DataFrame:
        return (1 + self.returns).cumprod()

    def best_portfolio_growth(self):
        if self.optimization_result is None:
            raise ValueError("Run generate_random_portfolios() before requesting the best portfolio path.")

        weights = self.optimization_result["weights"]
        path = (1 + self.compute_portfolio_returns(weights)).cumprod()
        path.name = "Optimal Portfolio"
        return path

    def get_asset_labels(self):
        return self.price_data.columns.tolist()
