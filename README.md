# Employee Management REST API

A simple and clean **Employee Management System** built using **Django REST Framework**. This project exposes REST APIs to manage employee records and demonstrates best practices such as ViewSets, filtering, pagination, and API documentation using **drf-spectacular**.

---

## 🚀 Features

* CRUD operations for Employee management
* RESTful API design using **ModelViewSet**
* Filtering using **django-filter**
* Search & ordering support
* Custom pagination
* CSV export endpoint
* Auto-generated API documentation (Swagger & Redoc)
* SQLite database (lightweight & assignment-friendly)

---

## 🛠️ Tech Stack

* Python 3.x
* Django
* Django REST Framework (DRF)
* SQLite
* django-filter
* drf-spectacular (OpenAPI 3 documentation)

---

## 📁 Project Structure

```
employee_management/
│
├── employee_management/
│   ├── settings.py
│   ├── urls.py
│
├── employee/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── filters.py
│   ├── pagination.py
│   ├── urls.py
│
├── manage.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone git@github.com:febilp/employee_management_sysem.git
cd employee_management
```

### 2️⃣ Create virtual environment (optional but recommended)

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\\Scripts\\activate      # Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Start development server

```bash
python manage.py runserver
```

---

## 🔗 API Endpoints

Base URL: `http://127.0.0.1:8000/api/`

| Method | Endpoint                 | Description             |
| ------ | ------------------------ | ----------------------- |
| POST   | `/employees/`            | Create employee         |
| GET    | `/employees/`            | List employees          |
| PUT    | `/employees/{id}/`       | Update employee (PUT)   |
| PATCH  | `/employees/{id}/`       | Partial update          |
| DELETE | `/employees/{id}/`       | Delete employee         |
| GET    | `/employees/export_csv/` | Export employees as CSV |

---

## 🔍 Query Parameters

### Filtering

```
/api/employees/?department=IT
```

### Search

```
/api/employees/?search=john
```

### Ordering

```
/api/employees/?ordering=age
```

### Pagination

```
/api/employees/?page=1&limit=5
```

---

## 📄 API Documentation

Interactive API documentation is available via **drf-spectacular**:

* Swagger UI:
  👉 `http://127.0.0.1:8000/api/docs/`

* Redoc UI:
  👉 `http://127.0.0.1:8000/api/redoc/`

* OpenAPI Schema:
  👉 `http://127.0.0.1:8000/api/schema/`

---

## 🧠 Design Decisions

* **ModelViewSet** used to reduce boilerplate and follow DRF conventions
* **django-filter** used for clean, reusable filtering logic
* **Custom pagination** to allow client-controlled page size with safe limits
* **drf-spectacular** used for accurate OpenAPI 3 documentation
* **SQLite** used as lightweight database as per assignment preference

---

## 🧪 Testing

APIs can be tested using:

* Swagger UI
* Postman
* cURL

---

## 📌 Notes

* Proper error handling is implemented for invalid IDs
* Code is structured and modular for easy scalability
* Bonus features (pagination, search, export) are included

---

## 👤 Author

**Febil**
Python Backend Developer

---

## ✅ Assignment Checklist

* [x] CRUD APIs
* [x] RESTful design
* [x] Filtering & search
* [x] Pagination
* [x] CSV export
* [x] Swagger documentation
* [x] Clean & readable code

---

✨ This project was developed as part of a technical assessment for a Python Developer role.
