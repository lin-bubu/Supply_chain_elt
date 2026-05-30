# Supply Chain ETL

A data pipeline project for extracting, transforming, and loading supply chain data into a MySQL database using PySpark.

## Project Structure

```
supply_chain_etl/
├── config.py                              # Database and API configuration loader
├── test.ipynb                             # Jupyter notebook for testing and exploration
├── data/
│   ├── DataCoSupplyChainDataset.csv      # Main supply chain dataset
│   ├── DescriptionDataCoSupplyChain.csv  # Dataset descriptions and metadata
│   └── tokenized_access_logs.csv          # Tokenized access logs data
├── .env.example                           # Example environment variables file
├── .env                                   # Environment variables (not committed)
└── .gitignore                             # Git ignore rules
```

## Overview

This project implements an ETL (Extract, Transform, Load) pipeline for supply chain data processing:

- **Extract**: Read data from CSV files
- **Transform**: Process and clean data using PySpark
- **Load**: Store processed data in a MySQL database

## Prerequisites

- Python 3.7+
- MySQL Server
- PySpark
- Required Python packages: `python-dotenv`

## Setup

### 1. Install Dependencies

```bash
pip install pyspark python-dotenv mysql-connector-python
```

### 2. Configure Environment Variables

Copy the example environment file and update with your credentials:

```bash
cp .env.example .env
```

Edit `.env` with your MySQL connection details:

```
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=supply_chain
MYSQL_PORT=3306
```

### 3. Start MySQL Service

Ensure MySQL is running and the database exists:

```sql
CREATE DATABASE IF NOT EXISTS supply_chain;
```

## Configuration

The `config.py` file loads database credentials from environment variables and provides helper functions:

- `get_db_config()`: Returns MySQL connection configuration
- `get_spark_jdbc_options()`: Returns JDBC connection options for Spark SQL

## Data Files

### DataCoSupplyChainDataset.csv
Main supply chain dataset containing operational data (~96 MB)

### DescriptionDataCoSupplyChain.csv
Metadata and field descriptions for the main dataset

### tokenized_access_logs.csv
Tokenized access logs data (~95 MB)

### Dataset Source
The dataset is available on Kaggle: https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis?resource=download

## Usage

### Running Tests & Exploration

Open and run `test.ipynb` in Jupyter:

```bash
jupyter notebook test.ipynb
```

This notebook contains exploratory data analysis and testing code.

## Development Notes

- Credentials and sensitive data are stored in `.env` and excluded from version control
- The project uses environment variables for secure configuration management
- Spark JDBC driver is configured for MySQL connections

