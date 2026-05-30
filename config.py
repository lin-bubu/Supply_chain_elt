"""
Configuration loader for database and API credentials.
Loads secrets from .env file instead of hardcoding them.
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def get_db_config():
    """Get MySQL database configuration from environment variables."""
    return {
        'host': os.getenv('MYSQL_HOST', 'localhost'),
        'user': os.getenv('MYSQL_USER', 'root'),
        'password': os.getenv('MYSQL_PASSWORD'),
        'database': os.getenv('MYSQL_DATABASE', 'supply_chain'),
        'port': int(os.getenv('MYSQL_PORT', 3306))
    }

def get_spark_jdbc_options():
    """Get JDBC connection options for Spark."""
    config = get_db_config()
    return {
        'url': f"jdbc:mysql://{config['host']}:{config['port']}/{config['database']}",
        'driver': 'com.mysql.cj.jdbc.Driver',
        'user': config['user'],
        'password': config['password']
    }
