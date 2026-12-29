"""Database configuration kept outside the repository."""
import os
from getpass import getpass


def connect():
    """Open an encrypted connection to a configured Azure SQL database."""
    import pyodbc

    required = ("AZURE_SQL_SERVER", "AZURE_SQL_DATABASE", "AZURE_SQL_USERNAME")
    missing = [key for key in required if not os.environ.get(key)]
    if missing:
        raise RuntimeError("Set these environment variables: " + ", ".join(missing))

    def quote(value):
        return "{" + value.replace("}", "}}") + "}"

    config = {
        "DRIVER": "ODBC Driver 18 for SQL Server",
        "SERVER": os.environ["AZURE_SQL_SERVER"],
        "DATABASE": os.environ["AZURE_SQL_DATABASE"],
        "UID": os.environ["AZURE_SQL_USERNAME"],
        "PWD": os.environ.get("AZURE_SQL_PASSWORD") or getpass("Database password: "),
        "Encrypt": "yes",
        "TrustServerCertificate": "no",
    }
    return pyodbc.connect(";".join(f"{key}={quote(value)}" for key, value in config.items()))
