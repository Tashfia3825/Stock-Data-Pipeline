"""Visualize high, low, and last prices from SQL or fictional sample data."""
import argparse
from contextlib import closing
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from db import connect


def load_data(ticker, sample=False):
    if sample:
        return pd.read_csv(Path(__file__).with_name("sample_data.csv"))
    with closing(connect()) as cnxn:
        return pd.read_sql_query("""
            SELECT ticker, day_high, day_low, day_last, data_date
            FROM dbo.finance
            WHERE ticker = ? AND data_date IS NOT NULL
            ORDER BY data_date
        """, cnxn, params=[ticker])


def plot_prices(table_df, output=None, sample=False):
    if table_df.empty:
        raise ValueError("No rows to plot.")
    table_df = table_df.copy()
    table_df["data_date"] = pd.to_datetime(table_df["data_date"])
    table_df = table_df.sort_values("data_date")
    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(10, 5))
    for field, label in [("day_high", "Day High"), ("day_last", "Last Price"),
                         ("day_low", "Day Low")]:
        ax.plot(table_df["data_date"], table_df[field], marker=".",
                linestyle="-", linewidth=1, label=label)
    ax.legend(loc="lower right")
    ax.set_title("Fictional stock data (offline demo)" if sample else "Stock price snapshots")
    ax.set_ylabel("Price")
    ax.set_xlabel("Snapshot date")
    fig.autofmt_xdate()
    fig.tight_layout()
    if output:
        fig.savefig(output, dpi=150)
        plt.close(fig)
    else:
        plt.show()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ticker", default="GOOG")
    parser.add_argument("--sample", action="store_true",
                        help="Use fictional sample data without a database")
    parser.add_argument("--output", help="Optional path to save the chart")
    args = parser.parse_args()
    plot_prices(load_data(args.ticker.strip().upper(), args.sample),
                args.output, args.sample)
