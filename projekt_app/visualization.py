import matplotlib.pyplot as plt
import seaborn as sns


class Plotter:
    @staticmethod
    def show_correlation_matrix(returns, title="Asset correlation matrix"):
        plt.figure(figsize=(10, 8))
        sns.heatmap(returns.corr(), annot=True, cmap="coolwarm", fmt=".2f")
        plt.title(title)
        plt.tight_layout()
        plt.show()

    @staticmethod
    def plot_efficient_frontier(result, title="Efficient Frontier"):
        plt.figure(figsize=(12, 8))
        scatter = plt.scatter(
            result["all_volatility"],
            result["all_returns"],
            c=result["all_sharpe"],
            cmap="viridis",
            alpha=0.5,
        )
        plt.colorbar(scatter, label="Sharpe Ratio")
        plt.scatter(
            result["volatility"],
            result["return"],
            c="red",
            s=80,
            edgecolors="black",
            label="Max Sharpe Portfolio",
        )
        plt.xlabel("Volatility")
        plt.ylabel("Expected Return")
        plt.title(title)
        plt.legend()
        plt.tight_layout()
        plt.show()

    @staticmethod
    def draw_cumulative_returns(cumulative_returns, title="Cumulative returns"):
        plt.figure(figsize=(12, 6))
        for asset_name in cumulative_returns.columns:
            plt.plot(cumulative_returns[asset_name], label=asset_name)
        plt.yscale("log")
        plt.title(title)
        plt.ylabel("Growth multiplier")
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.show()

    @staticmethod
    def compare_portfolio_with_benchmark(opt_path, benchmark_path, title="Optimal Portfolio vs Benchmark"):
        plt.figure(figsize=(12, 6))
        plt.plot(opt_path, label="Optimal Portfolio", linewidth=3, color="gold")
        plt.plot(benchmark_path, label="S&P 500", linestyle="--", color="black")
        plt.title(title)
        plt.ylabel("Portfolio value")
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.show()
