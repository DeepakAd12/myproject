# myproject

# Django Authentication API

A secure and scalable Authentication System built using Django and Django REST Framework.  
This project provides REST APIs for user registration, login, authentication, and password management.

---

## Features

- User Registration API
- User Login API
- Token-based Authentication
- Password Change API
- Password Reset via Email
- Protected User Profile API
- Secure password handling
- Postman collection included for easy testing

---

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite (default database)
- Postman (API testing)
- Git & GitHub

---

## Project Structure


myproject/
│
├── account/ # Authentication app
├── config/ # Project settings
├── manage.py # Django management file
├── requirements.txt # Project dependencies
├── .gitignore # Ignored files
├── README.md # Project documentation
├── DjangoAuthApi.postman_collection.json


---

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/DeepakAd12/myproject.git
cd myproject
2. Create virtual environment
python -m venv venv

Activate virtual environment:

Windows:

venv\Scripts\activate

Linux / Mac:

source venv/bin/activate
3. Install dependencies
pip install -r requirements.txt
4. Run migrations
python manage.py migrate
5. Run server
python manage.py runserver

Server will run at:

http://127.0.0.1:8000/
API Endpoints (Examples)
Feature	Endpoint Example
Register	/api/user/register/
Login	/api/user/login/
Profile	/api/user/profile/
Change Password	/api/user/changepassword/
Password Reset	/api/user/reset-password/

(Note: Actual endpoints may vary based on your implementation)

API Testing with Postman

Import this file into Postman:

DjangoAuthApi.postman_collection.json

Then test all authentication APIs easily.

Security Features

Token Authentication

Password hashing

Protected routes

Environment variable support

Author

Deepak Adhikari

GitHub:
https://github.com/DeepakAd12/myproject

Purpose of Project

This project was built to practice Django REST Framework authentication and backend API development. It demonstrates real-world backend skills required for Django backend developer roles.


---

## Final step

After pasting into README.md, run:

```bash
git add README.md
git commit -m "Added professional README"
git push
