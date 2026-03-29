# 🚀 Backend Developer Technical Assessment

## 📌 Overview

This project implements a simple data pipeline using Docker with three services:

* **Flask API** → Provides mock customer data
* **FastAPI Service** → Ingests data from Flask and stores it
* **PostgreSQL** → Stores customer data

### 🔄 Data Flow

Flask → FastAPI → PostgreSQL

---

## 🧰 Tech Stack

* Python 3.10+
* Flask
* FastAPI
* PostgreSQL
* SQLAlchemy
* Docker & Docker Compose

---

## 📂 Project Structure

```
project-root/
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt
└── pipeline-service/
    ├── main.py
    ├── database.py
    ├── ingestion.py
    ├── models.py
    ├── Dockerfile
    └── requirements.txt
```

---

## ⚙️ Setup & Run

### 1️⃣ Clone project

```
git clone <your-repo-link>
cd backend-assessment
```

### 2️⃣ Run using Docker

```
docker-compose up --build
```

---

## 🧪 API Testing

### 🔹 Flask API

```
GET http://localhost:5000/api/customers?page=1&limit=5
```

### 🔹 Ingest Data

```
POST http://localhost:8000/api/ingest
```

### 🔹 Get Customers (DB)

```
GET http://localhost:8000/api/customers?page=1&limit=5
```

---

## ✅ Features

* Pagination support
* Data ingestion pipeline
* PostgreSQL storage
* Dockerized services
* REST APIs

---

## ⚠️ Notes

* Data ingestion is triggered manually via `/api/ingest`
* Flask runs in development mode (sufficient for this project)

---

## 🎯 Conclusion

This project demonstrates a basic backend data pipeline using modern tools and containerization.

---
