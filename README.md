# 🏥 Smart Hospital Queue Management System

A scalable **Hospital Queue Management System** built with **Django** that streamlines patient registration, appointment scheduling, and queue management. The system uses **Role-Based Access Control (RBAC)** to provide secure access for administrators, doctors, receptionists, and patients while reducing waiting time through an automated priority-based queue.

---

## 🚀 Features

- 🔐 Role-Based Access Control (Admin, Doctor, Receptionist, Patient)
- 👨‍⚕️ Patient Registration & Profile Management
- 📅 Appointment Booking & Scheduling
- ⏳ Priority-Based Queue Management
- 📢 Automated Appointment Notifications
- 📊 Dashboard with Queue Statistics
- 🩺 Doctor Availability Management
- 📈 Analytics & Reporting
- 🔒 Secure Authentication & Authorization
- 📱 Responsive User Interface

---

## 🛠️ Tech Stack

### Backend
- Python
- Django
- Django ORM

### Database
- SQLite (Development)
- MySQL (Production Ready)

### Frontend
- HTML
- CSS
- Bootstrap
- JavaScript

### Other Tools
- Git
- GitHub

---

## 📂 Project Structure

```
Smart-Hospital-Queue-Management-System/
│
├── accounts/
├── analytics/
├── appointments/
├── doctors/
├── notifications/
├── patients/
├── queue_management/
├── config/
├── templates/
├── static/
├── manage.py
└── requirements.txt
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/Smart-Hospital-Queue-Management-System.git
```

```bash
cd Smart-Hospital-Queue-Management-System
```

### Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Create Superuser

```bash
python manage.py createsuperuser
```

### Run Development Server

```bash
python manage.py runserver
```

Open

```
http://127.0.0.1:8000/
```

---

## 👥 User Roles

### Admin

- Manage Doctors
- Manage Patients
- View Analytics
- Manage Queue
- System Configuration

### Doctor

- View Daily Appointments
- Update Patient Status
- Manage Availability

### Receptionist

- Register Patients
- Schedule Appointments
- Manage Queue

### Patient

- Book Appointment
- View Queue Position
- Check Appointment Status

---

## 📊 System Workflow

```
Patient Registration
        │
        ▼
Appointment Booking
        │
        ▼
Queue Generation
        │
        ▼
Priority Assignment
        │
        ▼
Doctor Consultation
        │
        ▼
Appointment Completion
```

---

## 📸 Screenshots

> Add screenshots here after completing the UI.

Example:

```
screenshots/
├── login.png
├── dashboard.png
├── appointment.png
├── queue.png
```

---

## 🎯 Future Enhancements

- SMS Notifications
- Email Notifications
- Online Payments
- Medical Records Module
- Video Consultation
- REST API
- Docker Deployment
- Redis Caching
- JWT Authentication
- PostgreSQL Support

---

## 📈 Project Highlights

- Built using Django's MVC architecture.
- Secure authentication with Role-Based Access Control.
- Efficient appointment scheduling and queue handling.
- Modular and scalable codebase.
- Clean project structure for easy maintenance.

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Add new feature"
```

4. Push changes

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Ajeet Yadav**

B.Tech CSE (AI & ML)

Python Backend Developer

Django • REST APIs • SQL • Git • DSA

---

⭐ If you found this project useful, please give it a Star!
