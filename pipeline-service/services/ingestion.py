import requests
from database import SessionLocal
from models.customer import Customer

FLASK_URL = "http://mock-server:5000/api/customers"

def ingest_data():
    db = SessionLocal()
    page = 1
    total = 0

    while True:
        res = requests.get(f"{FLASK_URL}?page={page}&limit=10").json()
        data = res["data"]

        if not data:
            break

        for c in data:
            existing = db.get(Customer, c["customer_id"])

            if existing:
                for k, v in c.items():
                    setattr(existing, k, v)
            else:
                db.add(Customer(**c))

            total += 1

        db.commit()
        page += 1

    return total