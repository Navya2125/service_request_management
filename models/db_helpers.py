from sqlalchemy import text     #(a SQLAlchemy function used to treat a string as a SQL statement.)

from models import db
def execute_query(query, params=None):
    with db.engine.begin() as connection:
        connection.execute(text(query), params or {})

def insert_record(query, params=None):
    with db.engine.begin() as connection:
        result = connection.execute(text(query), params or {})
        return result.lastrowid

def update_record(query, params=None):
    with db.engine.begin() as connection:
        result = connection.execute(text(query), params or {})
        return result.rowcount

def delete_record(query, params=None):
    with db.engine.begin() as connection:
        result = connection.execute(text(query), params or {})
        return result.rowcount

def fetch_records(query, params=None):
    with db.engine.connect() as connection:
        result = connection.execute(text(query), params or {})
        return [dict(row._mapping) for row in result]