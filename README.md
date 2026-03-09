# PostgreSQL DataFrame Loader

Small utility toolkit for loading **pandas DataFrames into PostgreSQL** with automatic schema generation and fast batch inserts.

## Features

* Create PostgreSQL tables automatically from pandas DataFrames
* Fast bulk inserts using `psycopg2.extras.execute_values`
* Simple connection utilities
* Lightweight and dependency-minimal

---

## Installation

Clone the repository:

```bash
git clone https://github.com/MmCg/pgloader-utils.git
cd pgloader-utils
```

Install in development mode:

```bash
pip install -e .
```

---

## Requirements

* Python 3.9+
* pandas
* psycopg2

---

## Project Structure

```
src/
  pgloader_utils/
      connection.py
      schema.py
      loader.py
```

### Modules

**connection**

Utilities for establishing PostgreSQL connections.

**schema**

Functions to create database tables based on DataFrame structure.

**loader**

Efficient loading of pandas DataFrames into PostgreSQL using batch inserts.

---

## Example Usage

```python
import pandas as pd
from pgloader_utils.connection import get_connection
from pgloader_utils.schema import create_table
from pgloader_utils.loader import load_to_database

df = pd.read_csv("data.csv")

conn = get_connection()

create_table(conn, df, "my_table")
load_to_database(conn, "my_table", df)

conn.close()
```

---

## Environment Variables

Database credentials can be configured using a `.env` file:

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=mydb
DB_USER=user
DB_PASSWORD=password
```

---

## Future Improvements

* automatic schema migrations
* COPY-based loading for very large datasets
* type inference improvements
* better logging

---

## License

MIT License
