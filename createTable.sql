-- Run on a dedicated Azure SQL practice database.
CREATE TABLE dbo.finance (
    ticker VARCHAR(255) NOT NULL,
    day_high FLOAT NULL,
    day_low FLOAT NULL,
    day_last FLOAT NULL,
    data_date DATETIME2 NOT NULL
);
