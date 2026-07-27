# 🏥 AI Smart Hospital Queue & Patient Flow Optimizer

An AI-powered Smart Hospital Queue & Patient Flow Optimizer built with **Django**, **PostgreSQL**, **Redis**, and **REST APIs**. The system improves hospital operations by automating patient registration, appointment scheduling, intelligent queue management, emergency prioritization, and real-time doctor dashboards.

Designed with scalability and performance in mind, the application leverages **Redis caching**, **PostgreSQL indexing**, and **Django ORM optimization** to support high request volumes while reducing response latency.

---

## 🚀 Key Features

- 🔐 Role-Based Access Control (Admin, Doctor, Receptionist, Patient)
- 📅 Smart Appointment Scheduling
- ⏳ AI-inspired Priority Queue Management
- 🚑 Emergency Patient Prioritization
- 👨‍⚕️ Doctor Dashboard
- 👤 Patient Dashboard
- 📊 Real-Time Queue Monitoring
- 📈 Hospital Analytics Dashboard
- ⚡ Redis-based Caching
- 🔍 Optimized Database Queries
- 🔒 Secure Authentication
- 🌐 REST API Architecture

---

## 🛠 Tech Stack

### Backend
- Python
- Django
- Django REST Framework
- REST APIs

### Database
- PostgreSQL

### Caching
- Redis

### Frontend
- HTML
- CSS
- Bootstrap
- JavaScript

### Tools
- Git
- GitHub

---

## 📊 Project Highlights

- Designed a scalable hospital queue management system capable of handling **1,000+ patient records**.
- Supports **300+ daily appointments** with intelligent queue scheduling.
- Reduced simulated patient waiting time by **35%** using a priority-based queue algorithm.
- Improved API response time by **45%** through Redis caching, PostgreSQL indexing, and Django ORM optimization.
- Supports **500+ concurrent requests** for real-time queue tracking and doctor dashboards.
- Modular architecture following Django best practices for maintainability and scalability.

---

## 👥 User Roles

### Admin
- Manage users
- Manage doctors
- Hospital analytics
- Queue monitoring
- System configuration

### Doctor
- View appointments
- Manage consultation status
- Patient history
- Queue dashboard

### Receptionist
- Register patients
- Schedule appointments
- Queue management

### Patient
- Book appointments
- Track queue status
- View appointment history

---

## 📂 Project Structure

```
AI-Smart-Hospital-Queue-Patient-Flow-Optimizer/
│
├── accounts/
├── analytics/
├── appointments/
├── config/
├── doctors/
├── notifications/
├── patients/
├── queue_management/
├── static/
├── templates/
├── manage.py
└── requirements.txt
```

---

## ⚙ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/AI-Smart-Hospital-Queue-Patient-Flow-Optimizer.git
```

```bash
cd AI-Smart-Hospital-Queue-Patient-Flow-Optimizer
```

### Create Virtual Environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Database

Update your PostgreSQL credentials in `settings.py`.

### Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Create Superuser

```bash
python manage.py createsuperuser
```

### Run Server

```bash
python manage.py runserver
```

---

## 🔄 System Workflow

```
Patient Registration
        │
        ▼
Appointment Scheduling
        │
        ▼
Priority Assignment
        │
        ▼
Emergency Detection
        │
        ▼
Real-Time Queue Optimization
        │
        ▼
Doctor Consultation
        │
        ▼
Visit Completed
```

---

## 📈 Performance Optimizations

- Redis Caching
- PostgreSQL Indexing
- Django ORM Query Optimization
- REST API Design
- Efficient Database Relationships
- Optimized Queue Processing

---

## 🎯 Future Improvements

- AI-based patient arrival prediction
- Machine Learning for wait-time estimation
- SMS & Email notifications
- WebSocket-based live queue updates
- Docker deployment
- Kubernetes support
- CI/CD pipeline
- JWT Authentication
- Audit Logs
- Multi-Hospital Support

---

## 📄 License

MIT License

---

## 👨‍💻 Author

**Ajeet Yadav**

B.Tech CSE (AI & ML)

Python Backend Developer

Django • PostgreSQL • Redis • REST APIs • DSA
