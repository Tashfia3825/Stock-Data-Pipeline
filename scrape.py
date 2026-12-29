"""Fetch a stock quote and store a snapshot in Azure SQL."""
import argparse
from datetime import datetime, timezone
from contextlib import closing
from db import connect


def collect_quote(ticker):
    import yfinance as yf

    stock = yf.Ticker(ticker).fast_info
    return (
        ticker,
        stock["dayHigh"] if "dayHigh" in stock else None,
        stock["dayLow"] if "dayLow" in stock else None,
        stock["lastPrice"] if "lastPrice" in stock else None,
        datetime.now(timezone.utc).replace(tzinfo=None),
    )


def insert_quote(quote):
    with closing(connect()) as cnxn:
        with closing(cnxn.cursor()) as cursor:
            cursor.execute("""
                INSERT INTO dbo.finance (ticker, day_high, day_low, day_last, data_date)
                VALUES (?, ?, ?, ?, ?)
            """, *quote)
        cnxn.commit()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ticker", default="GOOG", help="Ticker symbol to collect")
    args = parser.parse_args()
    insert_quote(collect_quote(args.ticker.strip().upper()))
    print("Row inserted successfully.")
