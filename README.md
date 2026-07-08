# Tree Mapper

Tree Mapper
Find, Share, and learn about real tree
## 📋 Overview

Brief paragraph explaining the purpose of the project, the problem it solves, and who it's for.
<!-- EXAM: 2-3 sentences are enough -->

## 🛠️ Tech Stack

- **Backend:** Django (Python 3)
- **Database:** MySQL
- **Frontend:** HTML, CSS, JavaScript, Bootstrap
- **Server:** AWS EC2 (Ubuntu), Nginx + Gunicorn
- **Version Control:** Git & GitHub

## ✨ Features

- Feature 1 <!-- e.g., User registration & login -->
- Feature 2 <!-- e.g., Admin dashboard -->
- Feature 3 <!-- e.g., CRUD operations for Tree -->

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- MySQL Server
- Git

### Installation (local)

```bash
# 1. Clone the repository
git clone https://github.com/ashammad99/Final_Repo.git
cd Final_Repo

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux / Mac

# 3. Install dependencies
pip install -r requirements.txt

# 4. Apply migrations
python manage.py migrate

# 5. Create an admin user
python manage.py createsuperuser

# 6. Run the development server
python manage.py runserver
```

Open `http://127.0.0.1:8000` in your browser.

### Database Configuration

Update `settings.py` with your MySQL credentials:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

## 📁 Project Structure

```
final_project/
├── final_project/        # Main settings (settings.py, urls.py, wsgi.py)
├── final_app/            # Main application (models, views, templates)
├── templates/           # HTML templates
├── static/              # CSS, JS, images
├── requirements.txt
└── manage.py
```

## 🌐 Deployment

Deployed on **AWS EC2** with Nginx + Gunicorn + MySQL.

Live demo: `http://YOUR_EC2_PUBLIC_IP` 

## 👤 Author

**Ahmed Hammad** 
- GitHub: [@ashammad99](https://github.com/ashammad99)

## 📄 License

This project was created as a final project for Full Stack Web Development. 
