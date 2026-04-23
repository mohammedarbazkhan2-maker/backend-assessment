import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://postgres:password@postgres:5432/customer_db"

engine = None

# Retry logic
for i in range(10):
    try:
        engine = create_engine(DATABASE_URL)
        conn = engine.connect()
        print("Connected to DB ✅")
        conn.close()
        break
    except Exception as e:
        print("Waiting for DB...", e)
        time.sleep(3)

if engine is None:
    raise Exception("Database connection failed ❌")

# ✅ ADD THESE (IMPORTANT)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()