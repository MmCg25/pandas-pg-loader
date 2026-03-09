"""
Utilities for creating PostgreSQL tables from pandas DataFrames
and loading data efficiently using batch inserts.
"""

from psycopg2 import sql
from psycopg2 import extras


type_mapping = {'int64' : 'integer', 
                'float64' : 'numeric', 
                'object' : 'varchar', 
                'str' : 'varchar', 
                'bool' : 'boolean', 
                'datetime64' : 'timestamp', 
                'category' : 'varchar', 
                'timedelta[ns]' : 'interval'}

"""
Mapping between pandas dtypes and PostgreSQL data types used when
automatically generating table schemas from DataFrames.
"""


def create_table(conn, tablename, df) -> None:
    """
    Create a PostgreSQL table based on the structure of a pandas DataFrame.

    The function first creates the table if it does not exist and then
    adds columns corresponding to the DataFrame columns. Column data types
    are inferred from the DataFrame dtypes using a predefined type mapping.

    Parameters
    ----------
    conn : psycopg2.extensions.connection
        Active PostgreSQL connection.
    tablename : str
        Name of the table to be created or modified.
    df : pandas.DataFrame
        DataFrame whose columns will be used to define the table schema.

    Notes
    -----
    - An `id SERIAL PRIMARY KEY` column is automatically created.
    - New columns are added using `ALTER TABLE ... ADD COLUMN IF NOT EXISTS`.
    - Data types are inferred using the `type_mapping` dictionary. "varchar" is set default if data type isn't mapped.
    """
    conn.autocommit = True
    cursor = conn.cursor()

    query_table = f"CREATE TABLE IF NOT EXISTS {tablename} (id SERIAL PRIMARY KEY)"
    cursor.execute(query_table)
    
    headers = df.columns.tolist()
    columns = [sql.SQL(
        "ADD COLUMN IF NOT EXISTS {column_name} {data_type}").format(
            column_name=sql.Identifier(column), 
            data_type=sql.Identifier(type_mapping.get(str(df[column].dtype), "varchar"))) 
            for column in headers]
    
    query_columns = sql.SQL(
            "ALTER TABLE {table_name} {table_columns}").format(
                table_name=sql.Identifier(tablename), 
                table_columns=sql.SQL(", ").join(columns)
                )
    cursor.execute(query_columns)
    cursor.close()


def load_to_database(conn, tablename, df, schema="public") -> None:
    """
    Insert the contents of a pandas DataFrame into a PostgreSQL table.

    This function performs a bulk insert using `psycopg2.extras.execute_values`
    for improved performance when inserting multiple rows.

    Parameters
    ----------
    conn : psycopg2.extensions.connection
        Active PostgreSQL connection.
    tablename : str
        Target table name.
    df : pandas.DataFrame
        DataFrame containing the data to insert.
    schema : str, default="public"
        Database schema where the table is located.

    Notes
    -----
    - Column names are taken directly from the DataFrame.
    - The function assumes that the table schema already matches
      the DataFrame structure.
    - The transaction is committed automatically after insertion.
    """    
    cursor = conn.cursor()
    headers = df.columns.tolist()
    data_values = df.values.tolist()
    query = sql.SQL("INSERT INTO {schema}.{tablename} ({columns}) VALUES %s").format(schema=sql.Identifier(schema), 
                                                                                     tablename=sql.Identifier(tablename), 
                                                                                     columns=sql.SQL(", ").join(map(sql.Identifier, headers)))
    extras.execute_values(cursor, query, data_values, page_size=1000)
    conn.commit()
    cursor.close()