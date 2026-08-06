# Python Workspace Projects 🚀

A collection of Python projects featuring a **Flask Authentication System** with a sliding UI and an interactive **Personal Library Manager** application.

---

## 📋 Table of Contents
- [Projects Overview](#-projects-overview)
  - [1. Flask Authentication Web App](#1-flask-authentication-web-app)
  - [2. Personal Library Manager](#2-personal-library-manager)
- [🛠️ Tech Stack & Prerequisites](#️-tech-stack--prerequisites)
- [🚀 Quick Start Guide](#-quick-start-guide)
  - [Running the Flask Auth Web App](#running-the-flask-auth-web-app)
  - [Running the Personal Library Manager](#running-the-personal-library-manager)
- [📁 Project Structure](#-project-structure)
- [🔒 Security & Features](#-security--features)
- [👤 Author](#-author)

---

## 💡 Projects Overview

### 1. Flask Authentication Web App
A full-stack Flask web application providing user authentication with a sliding tab interface (Login & Signup).

* **Features**:
  * ✨ Glassmorphism UI design with smooth sliding transitions between Login & Registration.
  * 🔐 Password hashing & verification using `werkzeug.security`.
  * 🔑 Session management with protected routes (`/home`).
  * 🚪 Secure logout route (`/logout`).

---

### 2. Personal Library Manager
A feature-rich console application designed to organize, sort, and track personal reading lists and book collections.

* **Features**:
  * 📚 **Add & Track Books**: Title, Author, Genre, Year, and Reading Status (*Read/Unread*).
  * 📊 **Reading Analytics Summary**: Instant percentage calculation of read vs unread books.
  * 🔍 **Search & Filter**: Search collections by author or list sorted by publication year.
  * 🗑️ **Management**: Remove books by title or format titles in bulk.
  * 💾 **Data Persistence**: Save and reload library data.

---

## 🛠️ Tech Stack & Prerequisites

* **Language**: Python 3.x
* **Framework**: Flask (Web Framework)
* **Libraries**: Werkzeug (Security & Password Hashing), Jupyter Notebook
* **Frontend**: HTML5, CSS3 (Glassmorphism, CSS Animations, Responsive Design)

---

## 🚀 Quick Start Guide

### Prerequisites
Make sure Python is installed on your system. Install dependencies:

```bash
pip install flask notebook
```

### Running the Flask Auth Web App

1. Navigate to the project directory:
   ```bash
   cd "projects (python)"
   ```
2. Launch the Flask development server:
   ```bash
   python "login page.py"
   ```
3. Open your browser and navigate to `http://127.0.0.1:5000/`.

---

### Running the Personal Library Manager

Open the Jupyter Notebook:
```bash
jupyter notebook "my personal library manager (1).ipynb"
```
Or run the Python cells directly in your preferred IDE (VS Code, PyCharm, or Jupyter).

---

## 📁 Project Structure

```text
projects (python)/
├── login page.py                      # Flask Application Server
├── login.html                         # Sliding Auth Interface (Login/Signup)
├── home page.html                     # Authenticated Dashboard
├── home page 2.html                   # Alternative Dashboard Layout
├── python libaray .html               # Web UI for Library Manager
├── my personal library manager (1).ipynb # Personal Library Console App Notebook
├── .gitignore                         # Git exclusion rules
└── README.md                          # Project Documentation
```

---

## 👤 Author

* **GitHub**: [@Harshavardhan8019](https://github.com/Harshavardhan8019)
* **Email**: thotaharshavardhan00@gmail.com
