-- Connect to the database
USE OlympicDB;
GO

-- Drop existing objects if they exist so we can recreate them
IF OBJECT_ID('dbo.v_CountryPerformance', 'V') IS NOT NULL DROP VIEW dbo.v_CountryPerformance;
IF OBJECT_ID('dbo.MedalTally', 'U') IS NOT NULL DROP EXTERNAL TABLE dbo.MedalTally;
IF OBJECT_ID('dbo.AthleteStats', 'U') IS NOT NULL DROP EXTERNAL TABLE dbo.AthleteStats;
GO

-- Ensure Data Source exists (It should, but just in case)
IF NOT EXISTS (SELECT * FROM sys.external_data_sources WHERE name = 'GoldContainer')
BEGIN
    CREATE EXTERNAL DATA SOURCE GoldContainer
    WITH ( LOCATION = 'abfss://gold@adlsolympicnikhil001.dfs.core.windows.net/' );
END
GO

-- Ensure File Format exists
IF NOT EXISTS (SELECT * FROM sys.external_file_formats WHERE name = 'DeltaFormat')
BEGIN
    CREATE EXTERNAL FILE FORMAT DeltaFormat
    WITH ( FORMAT_TYPE = DELTA );
END
GO

-- Create External Tables (Updated with larger VARCHAR limits)
CREATE EXTERNAL TABLE dbo.MedalTally (
    Country VARCHAR(100),
    Year INT,
    Season VARCHAR(20),
    Sport VARCHAR(100),
    Medal VARCHAR(100),
    MedalCount BIGINT
)
WITH (
    LOCATION = 'delta/medal_tally',
    DATA_SOURCE = GoldContainer,
    FILE_FORMAT = DeltaFormat
);
GO

CREATE EXTERNAL TABLE dbo.AthleteStats (
    Name VARCHAR(200),
    Sex VARCHAR(10),
    Country VARCHAR(100),
    TotalEvents BIGINT,
    TotalMedals BIGINT
)
WITH (
    LOCATION = 'delta/athlete_stats',
    DATA_SOURCE = GoldContainer,
    FILE_FORMAT = DeltaFormat
);
GO

CREATE EXTERNAL TABLE dbo.GenderStats (
    Year INT,
    Season VARCHAR(20),
    Sex VARCHAR(10),
    UniqueAthletes BIGINT
)
WITH (
    LOCATION = 'delta/gender_stats',
    DATA_SOURCE = GoldContainer,
    FILE_FORMAT = DeltaFormat
);
GO

-- View for Power BI
CREATE VIEW dbo.v_CountryPerformance AS
SELECT 
    Country,
    Year,
    Season,
    Sport,
    SUM(MedalCount) as TotalMedals
FROM dbo.MedalTally
GROUP BY Country, Year, Season, Sport;
GO
