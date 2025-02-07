from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from urllib.parse import quote_plus
import os

load_dotenv()

username = os.getenv('MYSQL_USER')
password = os.getenv('MYSQL_PASSWORD')
DB_URL = f"mysql+pymysql://{username}:{quote_plus(password)}@localhost:3306/company"

engine = create_engine(DB_URL)

SessionLocal = sessionmaker(bind=engine)

def get_db_metadata():
    """Fetch schema details and sample data for all tables using SQLAlchemy."""
    metadata = {}

    inspector = inspect(engine)
    tables = inspector.get_table_names()

    with SessionLocal() as session:
        for table in tables:
            columns = inspector.get_columns(table)
            schema = [{"Field": col["name"], "Type": str(col["type"])} for col in columns]

            query = text(f"SELECT * FROM {table} LIMIT 3")
            result = session.execute(query).fetchall()
            sample_data = [dict(row._mapping) for row in result]

            metadata[table] = {"schema": schema, "sample_data": sample_data}

    return metadata


if __name__ == "__main__":
    db_metadata = get_db_metadata()
    print(db_metadata)
