# KitchenKrew – (PRECOLLEGE REPO) Food Delivery Redefined

<div align="center">

![KitchenKrew Logo](static/logo.png)

[![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)

### _Bringing authentic, delicious food to every doorstep_

**50K+ Happy Customers** • **45+ Menu Items** • **4.8+ Average Rating**

[ Quick Start](#-quick-start) • [ Features](#-features) • [ Screenshots](#-screenshots) • [ Installation](#-installation--setup)

</div>

---

## Project Overview

> KitchenKrew is a full-stack food ordering system built with Django and TailwindCSS. Founded on the dream of serving exceptional food and creating memorable dining experiences, this platform features a complete restaurant management system with modern UI/UX design.

> **Founded in 2024** by a team of passionate food lovers, KitchenKrew started as a small kitchen with big dreams and an unwavering commitment to quality.

---

## Features

### **Customer Experience**

- **Dynamic Homepage** – Showcasing trending items, popular dishes, and special offers
- **Interactive Menu** – Browse through 45+ carefully crafted dishes with ratings & reviews
- **Seamless Checkout** – Complete order placement with delivery details
- **Contact Support** – 24/7 customer support with instant messaging

### **Admin Dashboard**

- **Order Management** – Track and manage all customer orders
- **Menu Control** – Add, edit, and manage food items with images
- **Analytics** – Monitor trending items and customer feedback
- **Customer Messages** – Handle support queries and feedback
- **Content Management** – Update promotional content and offers

### **Design & Technology**

- **Fully Responsive** – Perfect experience across all devices
- **Fast Loading** – Optimized performance with Django best practices
- **Modern UI/UX** – Clean design with TailwindCSS styling
- **Secure** – Proper form validation and data protection

### Note:

> ⚠️ Disclaimer: This project is created for academic and learning purposes only. All data (customers, ratings, etc.) are fictional.

---

## Architecture & Models

### **Database Models**

```python
# Core Menu System
├── MenuItem          # Main food items with pricing & details
├── TrendingItem      # Featured trending dishes
├── PopularItem       # Customer favorites
└── SalesItem         # Special offers & discounts

# Customer Interactions
├── OrderItem         # Complete order details with delivery info
└── ContactItem       # Customer queries and feedback
```

### **Project Structure**

```
🏠 KITCHENKREW/
├──  OnlineFoodOrderingSystem/   # Django project settings
├──  home/                       # Homepage & landing views
├──  menu/                       # Menu listings & item details
├──  checkout/                   # Cart & checkout process
├──  about/                      # Company story & info
├──  contact/                    # Contact forms & support
├──  adminKitchen/               # Custom admin dashboard
├──  media/menu_images/          # Dynamic product images
├──  static/                     # Static assets (images)
├──  templates/                  # HTML templates with inheritance
├──  venv/                       # Python virtual environment
├──  db.sqlite3                  # SQLite database
└──  manage.py                   # Django management commands
```

---

## Quick Start

### **Prerequisites**

- Python 3.8+ installed
- Git for version control

### **1-Minute Setup**

```bash
# Clone the repository
git clone https://github.com/Abhisek-Dash-Official/KitchenKrew.git

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate        # Linux/Mac
# venv\Scripts\activate         # Windows

# Install dependencies
pip install django Pillow

# Setup database
python manage.py makemigrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Launch the application
python manage.py runserver
```

🎉 **That's it!** Visit `http://localhost:8000` to see KitchenKrew in action!

---

## Screenshots

<div align="center">

### **Homepage Experience**

_Clean, modern design showcasing our best offerings_
<br><br>

![Home](Home.png)

### **Interactive Menu**

_Browse through our carefully curated selection of dishes_
<br><br>

![Menu](Menu.png)

### **Seamless Checkout**

_Simple, secure ordering process with real-time updates_
<br><br>

![Checkout](Checkout.png)
<br><br>

![Checkout2](Checkout2.png)
<br><br>

### **Order Confirmation**

_Instant feedback with order confirmation and tracking_
<br><br>

![message](message.png)

### **Contact & Support**

_24/7 customer support with multiple contact options_
<br><br>

![contact](Contact.png)
![contact2](Contact2.png)

### **Our Story**

_Learn about our journey and commitment to quality_
<br><br>
![about](About.png)

</div>

---

## Installation & Setup

### **Development Environment**

```bash
# 1. Clone and navigate
git clone https://github.com/Abhisek-Dash-Official/KitchenKrew.git

# 2. Virtual environment setup
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# 3. Install dependencies
pip install django Pillow

# 4. Database setup
python manage.py makemigrations home menu checkout contact adminKitchen
python manage.py migrate

# 5. Create superuser for admin access
python manage.py createsuperuser
# Username: admin
# Password: admin (or your preferred password)

# 6. Load sample data (optional) [Get sample Data on RESORCES]
python manage.py loaddata sample_data.json

# 7. Start development server
python manage.py runserver
```

### **Admin Panel Access**

- **URL:** `http://localhost:8000/admin/`
- **Features:** Manage menu items, view orders, handle customer messages
- **Login:** Use the superuser credentials you created

---

## Usage & Features

### **For Customers:**

1. **Browse Menu** – Explore our diverse food offerings
2. **Add to Cart** – Select items and customize your order
3. **Checkout** – Fill delivery details and place order
4. **Contact Us** – Reach out for support or feedback

### **For Restaurant Owners:**

1. **Admin Dashboard** – Comprehensive management interface
2. **Order Management** – Track and fulfill customer orders
3. **Menu Control** – Update items, prices, and availability
4. **Customer Insights** – View feedback and analytics

---

## 🛠️ Tech Stack

| Category       | Technology  | Purpose                   |
| -------------- | ----------- | ------------------------- |
| **Backend**    | Django 4.x  | Web framework & API       |
| **Frontend**   | TailwindCSS | Responsive UI styling     |
| **Database**   | SQLite      | Data storage & management |
| **Media**      | Pillow      | Image processing          |
| **Deployment** | Python/WSGI | Production deployment     |

---

## Key Highlights

- **50,000+ Happy Customers** served with excellence
- **45+ Menu Items** crafted with authentic recipes
- **4.8/5 Star Rating** from verified customer reviews
- **24/7 Service** – Always available for our customers
- **Fresh & Healthy** – Quality certified ingredients
- **Fast Delivery** – Optimized logistics and delivery

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

---

## About the Developer

<div align="center">

**Developed with Learing & Understanding by [ABHISEK DASH](https://github.com/Abhisek-Dash-Official/)**

_Building digital experiences that bring people together through food_

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Abhisek-Dash-Official/)

</div>

---

## **Ready to taste the difference?**

<div align="center">

### [**Get Started Now**](http://localhost:8000) • [📞 **Contact Support**](http://localhost:8000/contact) • [**Browse Menu**](http://localhost:8000/menu)

**KitchenKrew** – _Where every meal is a celebration_ 🎉

</div>
