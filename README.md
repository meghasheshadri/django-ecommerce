# Django E-Commerce Website

A full-stack e-commerce web application built with Django, featuring user authentication, a product catalog, dynamic cart management, and order processing.

## Features

- **User Authentication** – Register/login support with authenticated and guest checkout flows.
- **Product Catalog** – Browse products with images, prices, and digital/physical product types.
- **Dynamic Cart** – Add, remove, and update cart items with automatic order total and item count calculation.
- **Guest & Session Carts** – Guest users' carts are managed using browser cookies; logged-in users' carts are stored in the database.
- **Checkout & Orders** – Order completion handling with shipping address management for physical products.
- **PayPal Integration** – Payment workflow integrated using the PayPal API.

## Tech Stack

- **Backend:** Django, Python
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript
- **Payments:** PayPal API

## Project Structure

ecommerce/
├── ecommerce/          # Project settings, URLs, WSGI/ASGI config
├── store/              # Main app: models, views, cart & checkout logic
│   ├── models.py       # Customer, Product, Order, OrderItem, ShippingAddress
│   ├── views.py        # Store, cart, checkout, order processing views
│   ├── utils.py        # Cart helper functions (cookie/session cart data)
│   └── templates/store/
├── static/              # CSS, JS, images
├── manage.py
└── requirements.txt

## Getting Started

1. **Clone the repository**
```bash
   git clone https://github.com/meghasheshadri/django-ecommerce.git
   cd django-ecommerce
```

2. **Create a virtual environment and activate it**
```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
   pip install -r requirements.txt
```

4. **Run database migrations**
```bash
   python manage.py migrate
```

5. **Start the development server**
```bash
   python manage.py runserver
```

6. Visit `http://127.0.0.1:8000/` in your browser.

## How the Cart Works

- **Guest users:** Cart data is stored in a browser cookie (as JSON), so items persist across visits without needing an account.
- **Logged-in users:** Cart data is stored in the database, linked to the customer's `Order` and `OrderItem` records, and syncs automatically on login.

## Author

**Megha Sheshadri**