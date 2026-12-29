# Stock Data Pipeline — Python & Azure SQL

A coursework-based project that collects financial market data, stores structured price snapshots in SQL, and displays the results using Python. This is a technical data-engineering demonstration, not an investment or trading tool.

## Original project workflow

1. Fetch a ticker's day high, day low, and last price using yfinance.
2. Insert the snapshot into an Azure SQL table through a parameterized pyodbc query.
3. Read the stored rows into a Pandas DataFrame.
4. Visualize the price series with Matplotlib.

## Files

| File | Purpose |
| --- | --- |
| `scrape.py` | Market data collection and SQL insertion |
| `createTable.sql` | SQL table schema |
| `stockDisplay.py` | Data retrieval and charting |
| `db.py` | Environment-based database configuration |
| `sample_data.csv` | Entirely fictional data for an offline demonstration |
| `requirements.txt` | Python dependencies |

## Try the offline demo

Install Pandas and Matplotlib in a Python environment, then run:

```bash
pip install pandas matplotlib
python stockDisplay.py --sample
```

To save the chart instead of opening a window:

```bash
python stockDisplay.py --sample --output chart.png
```

No network connection or SQL credentials are required for sample mode.

## Run with a database (optional)

A configured Azure SQL practice database, Microsoft ODBC Driver 18 for SQL Server, and access to the market-data source are required.

1. Install dependencies: `pip install -r requirements.txt`.
2. Run `createTable.sql` in your own practice database, if the table does not already exist.
3. Set the following environment variables privately: `AZURE_SQL_SERVER`, `AZURE_SQL_DATABASE`, and `AZURE_SQL_USERNAME`. The program prompts for the database password, or uses `AZURE_SQL_PASSWORD` when set locally.
4. Run `python scrape.py --ticker GOOG` to save a quote.
5. Run `python stockDisplay.py --ticker GOOG` to chart stored snapshots.

## Portfolio and privacy

This portfolio edition is based on the original three-file coursework project. The database credentials and original connection identifiers were removed. The demo adds a shared configuration module, command-line options, timestamp ordering, a typed timestamp column, and an offline sample mode, with AI-assisted refactoring for portability. The original market-data collection, SQL storage, and charting workflow is preserved.

No real client or account information is included. Sample prices are fictional and are not intended for financial decisions. The offline chart was tested separately from the live Azure and market-data integrations.

**Tashfia Ahmed — Computer Science Honors Graduate**
