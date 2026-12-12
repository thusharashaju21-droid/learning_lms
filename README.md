# 🎓 Learning Management System (LMS)

A REST API-based Learning Management System developed using **Python, Django, and Django REST Framework**.

This project provides backend functionality to manage trainers, students, courses, modules, lessons, enrollments, and course reviews.

---

## 🚀 Project Overview

The Learning Management System is designed to simplify online learning management through RESTful APIs.

It supports different user roles, secure authentication, course management, and student learning activities.

## ✨ Key Features

- Custom User Model
- Student and Trainer Registration
- Token Authentication
- JWT Authentication
- Role-Based Permissions
- Course Management
- Module Management
- Lesson Management
- Student Enrollment
- Course Review and Rating
- Task Management
- CRUD Operations
- Database Relationships

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Django | Backend Framework |
| Django REST Framework | REST API Development |
| SQLite | Database |
| Simple JWT | JWT Authentication |
| Postman | API Testing |
| Git & GitHub | Version Control |

## 📂 Project Structure

```text
learning_lms/
│
├── accounts/
├── subject/
├── units/
├── chapter/
├── admission/
├── review/
├── works/
│
├── dev_lms/
├── manage.py
└── README.md
```

## 🔐 Authentication & Authorization

The project uses authentication and custom permissions to protect API endpoints.

- Token Authentication
- JWT Authentication
- Custom User Model
- Role-Based Access Control
- Trainer and Student Permissions

## 🔄 API Operations

The APIs support standard HTTP methods:

| Method | Operation |
|---|---|
| GET | Retrieve Data |
| POST | Create Data |
| PUT | Update Data |
| PATCH | Partial Update |
| DELETE | Delete Data |

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/thusharashaju21-droid/learning_lms.git
```

### 2. Navigate to the Project Folder

```bash
cd learning_lms
```

### 3. Create a Virtual Environment

```bash
python -m venv lms_env
```

### 4. Activate Virtual Environment

**Windows:**

```bash
lms_env\Scripts\activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

The development server will be available at:

```text
http://127.0.0.1:8000/
```

## 🧪 API Testing

APIs can be tested using:

- Postman
- VS Code REST Client

## 📚 Key Learnings

Through this project, I gained practical experience in:

- Django REST API Development
- Custom User Model Implementation
- Authentication and Authorization
- Custom Permissions
- Django ORM
- Database Relationships
- CRUD Operations
- API Testing

## 👩‍💻 Developer

**Thushara V S**

Python Full Stack Developer

- GitHub: [thusharashaju21-droid](https://github.com/thusharashaju21-droid)
- LinkedIn: [Thushara VS](https://linkedin.com/in/thushara-vs-)

---

⭐ If you find this project interesting, feel free to explore the repository!
