# 🏢 CoWorking

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Django](https://img.shields.io/badge/Django-5.x-darkgreen?logo=django)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple?logo=bootstrap)
![Status](https://img.shields.io/badge/Status-In_Development-yellow)

**CoWorking** is a web application built with **Django** and **Python**, using **Bootstrap** for the front-end.  
It helps users manage a coworking space by registering, logging in, managing profiles, and booking rooms.  
The project is designed to be continuously expanded and improved.

---

## 📚 Table of Contents

1. [✨ Main Features](#-main-features)  
2. [🛠 Technologies Used](#-technologies-used)  
3. [🚀 Installation & Usage](#-installation--usage)  
4. [📌 Project Status](#-project-status)  
5. [⚠️ Notes](#%EF%B8%8F-notes)

---

## ✨ Main Features

- 👤 **User Management**: register, log in, update profile, and delete account.  
- 🏠 **Room Management**: create, list, edit, and delete rooms.  
- 📅 **Booking Management**: create, list, edit, and delete room bookings.  
- 📚 **Class-Based Views (CBVs)**: follows Django best practices.  
- 🔒 **Access Control**: only authenticated users can create, edit, or delete bookings.  

---

## 🛠 Technologies Used

- 🐍 **Python 3.x**
- 🌐 **Django 5.x**
- 🎨 **Bootstrap 5**

---

## 🚀 Installation & Usage

1️⃣ **Clone the repository**  
> git clone https://github.com/barbimuro/python-coworkingproject
> cd CoWorking  

2️⃣ **Create a virtual environment**  
> python -m venv venv  

Activate it:  
> source venv/bin/activate   *(macOS / Linux)*  
> venv\Scripts\activate      *(Windows)*  

3️⃣ **Install dependencies**  
> pip install -r requirements.txt  

4️⃣ **Apply migrations**  
> python manage.py migrate  

5️⃣ **Create a superuser (optional)**  
> python manage.py createsuperuser  

6️⃣ **Run the server**  
> python manage.py runserver  

Then open your browser at 👉 [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 📌 Project Status

🧩 **Personal project**, actively in development and continuous improvement.

### 🔮 Planned features:
- 📖 Booking history per user  
- 🖼️ User profile images  
- 🧭 Advanced admin panel  
- 💅 UI and UX improvements  

---

## ⚠️ Notes

- 🧠 This repository is **personal** and not intended for external collaboration at this moment.  
- 📜 No specific license is included; usage rights are **personal**.

---
