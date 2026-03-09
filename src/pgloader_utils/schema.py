"""
Utility to create a PostgreSQL database to work with. 
If needed, .env might need to be modified to access correct database.
"""

from psycopg2 import sql

def create_database(conn, dbname) -> None:
    """
    Create a new PostgreSQL database if it does not already exist.

    Parameters
    ----------
    conn : psycopg2.extensions.connection
        Active PostgreSQL connection with sufficient privileges
        to create new databases.
    dbname : str
        Name of the database to create.

    Notes
    -----
    The connection is set to autocommit mode since PostgreSQL requires
    database creation commands to run outside of a transaction.
    """
    conn.autocommit = True
    cursor = conn.cursor()
    query = f"CREATE DATABASE {dbname}"
    cursor.execute(query)
    cursor.close()