from fastapi import FastAPI, HTTPException
from database import engine, Base, SessionLocal
from models.customer import Customer
from services.ingestion import ingest_data

app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.post("/api/ingest")
def ingest():
    count = ingest_data()
    return {"status": "success", "records_processed": count}

@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 10):
    db = SessionLocal()
    data = db.query(Customer).offset((page-1)*limit).limit(limit).all()
    return data

@app.get("/api/customers/{id}")
def get_customer(id: str):
    db = SessionLocal()
    c = db.get(Customer, id)
    if not c:
        raise HTTPException(404, "Not found")
    return c