# 🚆 RailMeal – Train Food Ordering & Delivery System

<h3 align="center">A Smart Online Food Ordering Platform for Train Passengers</h3>

<p align="center">
  <b>Order your favourite meals and enjoy convenient food delivery during your train journey!</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" />
  <img src="https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white" />
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" />
  <img src="https://img.shields.io/badge/Bootstrap-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white" />
</p>

---

## 📌 About The Project

RailMeal is a web-based train food ordering and delivery platform designed to make food ordering easier and more convenient for railway passengers.

The platform provides a centralized system connecting passengers, restaurants, and delivery partners to facilitate food ordering and delivery during train journeys.

It is developed using Python and Django with PostgreSQL as the database.

## ✨ Key Features

### 👤 User & Account Management
- User registration and authentication.
- Account management.
- User-oriented food ordering experience.

### 🍽️ Restaurant & Menu Management
- Restaurant management.
- Food menu management.
- Food item browsing.

### 🛒 Cart Management
- Add food items to cart.
- Manage cart items.
- Prepare orders before checkout.

### 📦 Order Management
- Place and manage food orders.
- Order processing.
- Order management workflow.

### 🚆 Train Management
- Dedicated train management module.
- Train-related ordering functionality.

### 🚚 Delivery Management
- Delivery management.
- Delivery partner management.
- Delivery workflow organization.

### 💳 Payment Management
- Dedicated payment module.
- Payment processing integration.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, JavaScript |
| UI Framework | Bootstrap |
| Database | PostgreSQL |
| Payment Gateway | Razorpay integration |
| Version Control | Git & GitHub |
| Development Environment | VS Code |

## 📂 Project Structure

```text
RailMeal/
│
├── accounts/
├── cart/
├── dashboard/
├── delivery/
├── delivery_partner/
├── home/
├── menu/
├── orders/
├── payments/
├── railmeal/
├── restaurants/
├── trains/
│
├── media/
├── static/
├── templates/
│
├── manage.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Muskan5103/RailMeal.git
```

### 2. Navigate to the project

```bash
cd RailMeal
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a local `.env` file and configure the required settings, including:

- Django secret key
- Debug configuration
- Allowed hosts
- PostgreSQL database credentials
- Razorpay API credentials, if payment functionality is enabled

Never upload your actual secrets or API keys to GitHub.

### 7. Configure PostgreSQL

Create a PostgreSQL database and configure its connection details in your environment settings.

### 8. Apply migrations

```bash
python manage.py migrate
```

### 9. Create superuser

```bash
python manage.py createsuperuser
```

### 10. Start the development server

```bash
python manage.py runserver
```

Visit:

`http://127.0.0.1:8000/`

## 🎯 Project Objectives

- Simplify food ordering during train journeys.
- Connect passengers with restaurants.
- Organize food orders and delivery operations.
- Provide a structured restaurant and menu management system.
- Support convenient online payment processing.

## 🔮 Future Enhancements

- Enhanced train and station-based food discovery.
- Real-time delivery tracking.
- Improved order notifications.
- Restaurant ratings and reviews.
- Enhanced payment and order status management.

## 👩‍💻 Developed By

**Muskan Mahajan**

Full Stack Python Developer | Django Developer

- GitHub: [Muskan5103](https://github.com/Muskan5103)
- LinkedIn: [Muskan Mahajan](https://www.linkedin.com/in/muskan-mahajan-a70209252/)

---

<p align="center">
  ⭐ Thanks for exploring RailMeal!
  <br/>
  <b>Making train journeys more delicious, one order at a time.
