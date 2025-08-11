# Smart Digital Library System

A Django-based web application for managing and accessing a smart digital library.  
It allows users to browse, search, and manage digital resources with ease.

## 📌 Features
- User registration and login
- Book/resource management
- Profile management
- Search functionality
- Admin panel for managing content

## 🛠 Requirements
- Python 3.8+
- Django 4.x
- SQLite (default) or any other configured database

## 🚀 Installation & Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "SMART DIGITAL LIBRARY SYSTEM"
2. Create a virtual environment

python -m venv venv

source venv/bin/activate   # On macOS/Linux

venv\Scripts\activate      # On Windows


3. Install dependencies

pip install -r requirements.txt

4. Run database migrations

python manage.py migrate

5. Create a superuser

python manage.py createsuperuser

6. Start the development server

python manage.py runserver

7. Open your browser and go to

http://127.0.0.1:8000/
