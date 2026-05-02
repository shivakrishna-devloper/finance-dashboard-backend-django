# 💰 Finance Dashboard Backend (Django + DRF)

A scalable RESTful backend for a Finance Dashboard system built using **Django**, **Django REST Framework**, and **PostgreSQL**.
It supports **JWT authentication**, **role-based access control**, financial record management, and analytics APIs with interactive Swagger documentation.

---

## 🚀 Features

### 🔐 Authentication & Authorization

* JWT-based authentication using SimpleJWT
* Secure login & registration APIs
* Role-Based Access Control (RBAC):

  * **Admin**
  * **Analyst**
  * **Viewer**

---

### 👥 User Management

* Admin-controlled role assignment via Django Admin
* Secure user registration system
* Current user profile API (`/me`)

---

### 💰 Financial Records Management

* Create, update, and delete financial records
* Soft delete (preserves historical data)
* Advanced filtering:

  * Type (income / expense)
  * Category
  * Date range
* Pagination-ready API design

---

### 📊 Dashboard Analytics

* Total income, expenses, and net balance
* Category-wise aggregation
* Monthly financial trends
* Recent activity tracking

---

### 📄 API Documentation

* Swagger UI → `/swagger/`
* ReDoc → `/redoc/`

---

## 🏗️ Tech Stack

| Technology            | Purpose               |
| --------------------- | --------------------- |
| Django                | Backend framework     |
| Django REST Framework | API development       |
| PostgreSQL            | Database              |
| SimpleJWT             | Authentication        |
| drf-yasg              | Swagger documentation |

---

## 📂 Project Structure

```bash
finance_dashboard/
├── config/
│   ├── settings.py
│   ├── urls.py
│
├── users/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── records/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── dashboard/
│   ├── views.py
│   ├── urls.py
│
├── core/
│   ├── permissions.py
```

---

## 🔗 API Endpoints

### 🔐 Authentication

| Method | Endpoint              | Description           |
| ------ | --------------------- | --------------------- |
| POST   | `/api/auth/register/` | Register new user     |
| POST   | `/api/auth/login/`    | Login & get JWT token |
| GET    | `/api/auth/me/`       | Get current user      |

---

### 💰 Records

| Method | Endpoint             | Description        |
| ------ | -------------------- | ------------------ |
| GET    | `/api/records/`      | Get all records    |
| GET    | `/api/records/{id}/` | Get single record  |
| POST   | `/api/records/`      | Create record      |
| PUT    | `/api/records/{id}/` | Update record      |
| DELETE | `/api/records/{id}/` | Soft delete record |

---

### 📊 Dashboard

| Method | Endpoint          | Description              |
| ------ | ----------------- | ------------------------ |
| GET    | `/api/dashboard/` | Full analytics dashboard |

---

## 🔍 Filtering Support

```bash
/api/records/?type=income
/api/records/?category=Salary
/api/records/?startDate=2025-01-01&endDate=2025-12-31
```

---

## 🔐 Role Permissions

| Action         | Viewer | Analyst | Admin |
| -------------- | ------ | ------- | ----- |
| View records   | ✅      | ✅       | ✅     |
| Create records | ❌      | ✅       | ✅     |
| Update records | ❌      | ✅       | ✅     |
| Delete records | ❌      | ❌       | ✅     |

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone https://github.com/shivakrishna-devloper/finance-dashboard-backend-django.git
cd finance-dashboard-backend-django
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure PostgreSQL

Update `config/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'finance_db',
        'USER': 'postgres',
        'PASSWORD': 'yourpassword',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

---

### 5️⃣ Run Migrations

```bash
python manage.py migrate
```

---

### 6️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

---

### 7️⃣ Run Server

```bash
python manage.py runserver
```

---

## 🌐 Access URLs

| Feature      | URL         |
| ------------ | ----------- |
| Admin Panel  | `/admin/`   |
| Swagger Docs | `/swagger/` |
| ReDoc        | `/redoc/`   |
| API Base     | `/api/`     |

---

## 🧠 Design Decisions

* PostgreSQL chosen for better aggregation and analytics queries
* JWT used for stateless and scalable authentication
* Soft delete ensures financial data is never lost
* Custom permission classes for clean RBAC implementation

---

## 📌 Future Enhancements

* Redis caching for dashboard APIs
* Celery for background tasks
* Docker containerization
* Advanced analytics endpoints

---

## 👨‍💻 Author

Shiva Krishna Koduri  
GitHub: https://github.com/shivakrishna-devloper
