# 📖 Address Book API (FastAPI)

A simple FastAPI application that supports:

- Creating, updating, and deleting addresses  
- Listing all addresses  
- Fetching nearby addresses using latitude/longitude & radius  
- SQLite database using SQLModel  

---

## 🚀 How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the server
Run this from the project root:
```bash
uvicorn app.main:app --reload
```

Server runs at:
```
http://127.0.0.1:8000
```

---

## 📘 API Docs

### Swagger UI
```
http://127.0.0.1:8000/docs
```

### ReDoc
```
http://127.0.0.1:8000/redoc
```

---

## 🧪 Testing Endpoints

### 1. Create Address
**POST** `/addresses`

Example body:
```json
{
  "name": "Home",
  "street": "Baker St",
  "city": "London",
  "country": "UK",
  "latitude": 51.5,
  "longitude": -0.1
}
```

---

### 2. Get Address
**GET** `/addresses/1`

---

### 3. Update Address
**PUT** `/addresses/1`

Example body:
```json
{
  "city": "New London"
}
```

---

### 4. Delete Address
**DELETE** `/addresses/1`

---

### 5. List All Addresses
**GET** `/addresses`

---

### 6. Nearby Search
**GET** `/addresses/nearby?lat=51.5&lon=-0.1&radius_km=10`

---
