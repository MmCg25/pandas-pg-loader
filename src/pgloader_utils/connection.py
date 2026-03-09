"""
Utility to get a connection to a PostgreSQL database.
"""

import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()
def get_connection():
    """
    Create a PostgreSQL database connection using environment variables.

    The connection parameters are loaded from environment variables defined
    in a `.env` file or in the system environment.

    Expected variables:
        DB_NAME
        DB_USER
        DB_PASSWORD
        DB_HOST
        DB_PORT

    Returns
    -------
    psycopg2.extensions.connection
        An active connection object to the PostgreSQL database.

    Raises
    ------
    psycopg2.DatabaseError
        If the connection to the database fails.
    """    
    conn = psycopg2.connect(
        dbname = os.getenv("DB_NAME"),
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD"),
        host = os.getenv("DB_HOST"),
        port = os.getenv("DB_PORT"))
    return conn

