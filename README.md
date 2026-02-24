# UMS Replica - Setup Guide

A production-ready Student Management System built with Flask, SQLAlchemy, and Bootstrap 5.

## 🚀 Getting Started

Follow these steps to set up the project on your local machine.

### 1. Prerequisites
- Python 3.8 or higher
- MySQL or PostgreSQL (Optional, defaults to SQLite)

### 2. Installation

1.  **Extract the project** to your desired directory.
2.  **Navigate to the project directory**:
    ```bash
    cd "UMS Replica"
    ```
3.  **Create a virtual environment** (Recommended):
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
4.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

### 3. Configuration

1.  Open the `.env` file.
2.  Update the `SECRET_KEY` for production.
3.  (Optional) Set `DATABASE_URL` if using MySQL/PostgreSQL:
    ```
    DATABASE_URL=mysql+mysqlconnector://root:password@localhost/ums_db
    ```

### 4. Database Initialization

Run the initialization script to create the database tables and a default admin user:
```bash
python init_db.py
```
**Default Credentials:**
- **Username:** `admin`
- **Password:** `password`

### 5. Running the Application

Start the development server:
```bash
python run.py
```
Open your browser and navigate to `http://127.0.0.1:5000`.

---

## 🛠 Features

- **Authentication:** Secure login/logout with Flask-Login and password hashing.
- **Admin Dashboard:** Overview of student statistics and recent activities.
- **Student Management:**
  - Complete CRUD operations.
  - Profile image upload.
  - Search by name, roll number, or email.
  - Filter by department.
  - Pagination for student records.
- **Responsive UI:** Modern design using Bootstrap 5 and custom CSS.
- **Security:** CSRF protection, secure file uploads, and session management.

## 📁 Project Structure

```
/app
  /auth         # Authentication Blueprint
  /students     # Student Management Blueprint
  /main         # Dashboard & General Routes
  /templates    # HTML Templates (Jinja2)
  /static       # CSS, JS, and Uploaded Images
config.py       # App configuration
run.py          # Entry point
init_db.py      # Database setup script
.env            # Environment variables
requirements.txt
```
