# Forum Diskusi Web Application

A full-stack simple web application for a discussion forum. This project features a robust RESTful API backend built with **Flask** and a clean, responsive user interface frontend using native **HTML, CSS, and JavaScript**.

## Features
* **User Authentication**: Secure user registration and login with password hashing (`werkzeug.security`).
* **Database Persistence**: Fully integrated with MySQL database to handle users and future post data.
* **Modular Codebase**: Clear separation of concerns with a backend MVC-like structure (Models, Routes, Utils) and a dedicated frontend architecture.

---

## Project Structure

Based on the directory tree, the project is divided into two main parts:

```text
FORUM/
├── forum-backend/
│   ├── models/
│   │   └── user.py          # Database operations for User
│   ├── routes/
│   │   └── auth.py          # Authentication endpoints (Register/Login)
│   ├── utils/
│   │   └── helpers.py       # Password hashing helper functions
│   ├── app.py               # Main Flask application entry point
│   ├── config.py            # Database & App configurations
│   └── requirements.txt     # Backend dependencies
└── forum-frontend/
    ├── css/
    │   └── styles.css       # Frontend styling
    ├── js/
    │   └── app.js           # Frontend API consumer fetching posts
    └── index.html           # Main user interface
``` 
## Installation & Setup
Prerequisites
Make sure you have the following installed on your local machine:

Python 3.x
MySQL Server
