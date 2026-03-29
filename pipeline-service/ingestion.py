import requests
from database import SessionLocal
from models import Customer

FLASK_URL = "http://mock-server:5000/api/customers"
# FLASK_URL = "http://host.docker.internal:5000/api/customers"

def ingest_data():
    session = SessionLocal()
    page = 1
    total = 0

    try:
        while True:
            print(f"Fetching page {page}...")
            res = requests.get(f"{FLASK_URL}?page={page}&limit=10")
            data = res.json()

            customers = data.get('data', [])
            if not customers:
                break

            for c in customers:
                existing = session.get(Customer, c['customer_id'])
                if existing:
                    for key, value in c.items():
                        setattr(existing, key, value)
                else:
                    session.add(Customer(**c))

            session.commit()
            total += len(customers)
            page += 1
            
    except Exception as e:
        print(f"Error during ingestion: {e}")
        session.rollback() # Error aane par changes cancel karne ke liye
    finally:
        session.close() # <--- Yahan close karna sabse sahi hai
        print(f"Session closed safely.")

    print(f"Ingestion complete. Total: {total}")
    return total

# def ingest_data():
    session = SessionLocal()
    page = 1
    total = 0

    while True:
        print(f"Fetching page {page}...")
        res = requests.get(f"{FLASK_URL}?page={page}&limit=10")
        data = res.json()

        customers = data['data']
        if not customers:
            break

        for c in customers:
            existing = session.get(Customer, c['customer_id'])
            if existing:
                for key, value in c.items():
                    setattr(existing, key, value)
            else:
                session.add(Customer(**c))

        session.commit()
        total += len(customers)
        page += 1
    
    print(f"Ingestion complete. Total: {total}")

    return total