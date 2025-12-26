# eCommerce Store - Django Project

A complete mini eCommerce web application built with Django, featuring product management, user authentication, shopping cart functionality, and order processing.

## 🎯 Project Overview

This is a fully functional eCommerce platform with the following features:
- Product catalog with search and filtering
- User registration and authentication
- Shopping cart system
- Order management
- Admin panel for product management
- Responsive design with Bootstrap

## 🔧 Tech Stack

- **Backend**: Django 4.2.7 (Python)
- **Frontend**: HTML, CSS, Bootstrap 5.3.0
- **Database**: PostgreSQL
- **Additional**: Font Awesome icons, WhiteNoise for static files

## 📦 Core Features

### ✅ Implemented Features

1. **Product Management**
   - Product listing with images, prices, and descriptions
   - Product detail pages with related products
   - Stock management and availability status
   - Admin panel for CRUD operations

2. **User Authentication**
   - User registration with email and name
   - Login/logout functionality
   - User profile management

3. **Shopping Cart System**
   - Session-based cart for anonymous users
   - Database-based cart for authenticated users
   - Add/remove items with quantity management
   - Cart persistence across sessions

4. **Order Management**
   - Checkout process with shipping information
   - Order confirmation and tracking
   - Order history for users
   - Order status management (pending, processing, shipped, delivered, cancelled)

5. **Search & Filtering**
   - Product search by title and description
   - Price range filtering
   - Responsive search interface

6. **Admin Panel**
   - Complete product management
   - Order tracking and status updates
   - Cart and user management
   - Inline editing capabilities

## 📁 Project Structure

```
ecommerce/
├── ecommerce_site/          # Main project directory
│   ├── __init__.py
│   ├── settings.py          # Django settings with Neon PostgreSQL config
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
├── store/                   # Main app directory
│   ├── __init__.py
│   ├── admin.py             # Admin panel configuration
│   ├── apps.py              # App configuration
│   ├── forms.py             # User forms (registration, search, checkout)
│   ├── models.py            # Database models
│   ├── urls.py              # App URL patterns
│   ├── views.py             # View functions
│   └── management/          # Management commands
│       ├── __init__.py
│       └── commands/
│           ├── __init__.py
│           └── add_sample_products.py
├── templates/               # HTML templates
│   ├── base.html            # Base template with navigation
│   ├── store/               # Store app templates
│   │   ├── home.html        # Product listing page
│   │   ├── product_detail.html
│   │   ├── cart.html        # Shopping cart
│   │   ├── register.html    # User registration
│   │   ├── checkout.html    # Checkout process
│   │   ├── order_confirmation.html
│   │   ├── order_history.html
│   │   └── order_detail.html
│   └── registration/        # Authentication templates
│       ├── login.html       # Login form
│       ├── logged_out.html  # Logout confirmation
│       ├── password_change_form.html
│       └── password_change_done.html
├── static/                  # Static files
│   └── css/
│       └── style.css        # Custom CSS styles
├── media/                   # User uploaded files (product images)
├── requirements.txt         # Python dependencies
├── manage.py               # Django management script
├── env.example             # Environment variables template
└── README.md               # This file
```

## 🚀 Setup Instructions

### Prerequisites

1. **Python 3.8+** installed on your system
2. **PostgreSQL** database (local or cloud like Neon)
3. **pip** (Python package installer)

### Step 1: Clone/Download the Project

```bash
# If using git
git clone <repository-url>
cd ecommerce

# Or download and extract the project files
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment Variables

Create a `.env` file in the project root:

```bash
# Copy the example environment file
cp env.example .env
```

**For Local PostgreSQL:**
```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True

# Database Configuration (Local PostgreSQL)
DATABASE_URL=postgresql://username:password@localhost:5432/database_name
```

**For Neon PostgreSQL (Recommended):**
```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True

# Database Configuration (Neon PostgreSQL)
DATABASE_URL=postgresql://username:password@host:port/database?sslmode=require
```

### Step 4: Run Database Migrations

```bash
python manage.py makemigrations store
python manage.py migrate
```

### Step 5: Create Superuser

```bash
python manage.py createsuperuser
```

### Step 6: Add Sample Products (Optional)

```bash
python manage.py add_sample_products
```

### Step 7: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## 🔐 Admin Panel

Access the admin panel at `http://127.0.0.1:8000/admin/`

Use the superuser credentials you created to:
- Add/edit/delete products
- Manage orders and their status
- View user accounts and carts
- Monitor the entire eCommerce system

## 🛒 Using the Application

### For Customers:

1. **Browse Products**: Visit the homepage to see all available products
2. **Search & Filter**: Use the search bar and price filters to find specific items
3. **View Details**: Click on any product to see full details and add to cart
4. **Register/Login**: Create an account or login to save your cart and place orders
5. **Shopping Cart**: Add items to cart, adjust quantities, and proceed to checkout
6. **Place Orders**: Complete checkout with shipping information
7. **Track Orders**: View order history and track order status

### For Administrators:

1. **Product Management**: Add new products with images, descriptions, and pricing
2. **Inventory Control**: Update stock levels and product availability
3. **Order Processing**: Update order status and track fulfillment
4. **User Management**: Monitor user accounts and activity

## 📦 Sample Products

The project includes a management command to add sample products:

```bash
python manage.py add_sample_products
```

This will add 12 professional products including:
- **Electronics**: iPhone 15 Pro Max, Samsung Galaxy S24 Ultra, MacBook Air M3
- **Audio**: Sony WH-1000XM5, Bose QuietComfort 45
- **Cameras**: Canon EOS R6 Mark II, GoPro HERO11 Black
- **Home Entertainment**: Samsung 65" QLED 4K TV
- **Computers**: Dell XPS 13 Plus, iPad Pro 12.9" M2
- **Fashion**: Nike Air Jordan 1 Retro
- **Wearables**: Apple Watch Series 9

## 🎨 Customization

### Styling
- Modify `static/css/style.css` for custom styling
- Update Bootstrap classes in templates for different themes
- Add custom JavaScript in templates or create separate JS files

### Features
- Add product categories in `models.py`
- Implement payment gateway integration
- Add email notifications for orders
- Create product reviews and ratings system

## 🔧 Configuration Options

### Database
The project is configured for PostgreSQL by default. To use a different database:

1. Update `DATABASES` in `settings.py`
2. Install appropriate database adapter
3. Update `requirements.txt`

### Static Files
- Static files are served by WhiteNoise in development
- For production, configure your web server to serve static files
- Media files are served by Django in development

### Security
- Change `SECRET_KEY` in production
- Set `DEBUG=False` in production
- Configure `ALLOWED_HOSTS` for your domain
- Use HTTPS in production

## 🐛 Troubleshooting

### Common Issues:

1. **Database Connection Error**
   - Verify PostgreSQL is running (local) or connection string is correct (Neon)
   - Check database credentials in `.env`
   - Ensure database exists

2. **Template Errors**
   - Ensure all templates are in correct directories
   - Check for missing `registration/` templates for login/logout

3. **Static Files Not Loading**
   - Run `python manage.py collectstatic`
   - Check `STATIC_URL` and `STATIC_ROOT` settings

4. **Media Files Not Uploading**
   - Ensure `MEDIA_URL` and `MEDIA_ROOT` are configured
   - Check file permissions on media directory

5. **Migration Errors**
   - Run `python manage.py makemigrations store` for store app
   - Run `python manage.py migrate` to apply migrations

6. **No Products Showing**
   - Run `python manage.py add_sample_products` to add sample data
   - Check admin panel for product status (is_active=True)

### Quick Fix Commands:

```bash
# Reset migrations (if needed)
python manage.py makemigrations store
python manage.py migrate

# Add sample data
python manage.py add_sample_products

# Create superuser
python manage.py createsuperuser

# Check for issues
python manage.py check
```

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For support or questions:
- Create an issue in the repository
- Contact the development team
- Check the Django documentation

---

**Happy Shopping! 🛍️** 