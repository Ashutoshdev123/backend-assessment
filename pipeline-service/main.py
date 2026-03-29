from fastapi import FastAPI, HTTPException
from database import engine, Base, SessionLocal
from models import Customer
from ingestion import ingest_data

app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.post("/api/ingest")
def ingest():
    count = ingest_data()
    return {"status": "success", "records_processed": count}

# @app.get("/api/customers")
# def get_customers(page: int = 1, limit: int = 10):
#     session = SessionLocal()
#     offset = (page - 1) * limit

#     data = session.query(Customer).offset(offset).limit(limit).all()
#     return data

@app.get('/api/customers')
def get_customers(page: int = 1, limit: int = 10):
    with open('customers.json', 'r') as f:
        data = json.load(f)
    
    # Pagination logic (optional)
    start = (page - 1) * limit
    end = start + limit
    sliced_data = data[start:end]
    
    return {"data": sliced_data}


@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str):
    session = SessionLocal()
    customer = session.get(Customer, customer_id)

    if not customer:
        raise HTTPException(status_code=404, detail="Not found")

    return customer



