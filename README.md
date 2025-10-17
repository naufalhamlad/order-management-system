# Client Order Management System

A Django based web application for managing client and orders information for a consulting firm

### Features

- **User authentication**: Secure login/logout system with role based permissions
- **Dashboard**: Overview of total clients, orders and order status breakdown
- **Client Management**: Add, edit, delete and search clients
- **Order Management**: Create, update, delete orders with status tracking and filtering 
- **Permissions**: Different access levels for admin and non admin
- **Responsive UI**: Bootstrap based interface that works on all devices
- **CSV export**: Export all clients or orders in CSV format

### Tech stack

- **Backend**: Django 5.2.7
- **Database**: SQLite
- **Frontend**: Bootstrap 5, HTML5
- **Python**: Python 3.13.1

## Installation and setup

1. Create virtual environment 

```bash
    python -m venv venv
   
    # Activate on Windows:
    venv\Scripts\activate
   
    # Activate on Mac/Linux:
    source venv/bin/activate
```

2. Install dependencies 

```bash
    pip install -r requirements.txt
```

3. Run migrations 

```bash
    python manage.py migrate
```

4. Create superuser (admin)

```bash
    python manage.py createsuperuser
```

    Follow the prompts to create your superuser

5. Load sample data 

```bash
    python manage.py loaddata sampledata.json
```

6. Run the server

```bash
    python manage.py runserver 
```

Visit http://127.0.0.1:8000/login in your browser

### Prerequisites
- Python 3.8 or higher
- pip (python package manager)

## Usage 

### User roles

**Admin/Superuser**:
- Full access to all features
- Can delete any client and orders
- Can edit any order

**Regular staff**
- Can view, add and edit clients
- Can view and add orders
- Can only edit their own orders
- Cannot delete anything 

### Adding sample data 

- Can add sample data through '/admin' by clicking "Manage Clients" or "Manage Orders"
- Or use the sampledata.json provided

## Project structure 

order_management/
├── orders/                    # Main Django app
│   ├── fixtures/              # Sample data
│   ├── migrations/            # Database migrations
│   ├── templates/orders/      # HTML templates
│   ├── admin.py               # Admin configuration
│   ├── forms.py               # Django forms
│   ├── models.py              # Database models
│   ├── urls.py                # URL routing
│   └── views.py               # View logic
├── order_management/          # Project settings
├── db.sqlite3                 # Database file
├── manage.py                  # Django management script
└── requirements.txt           # Python dependencies

## Models

### Client
- Name
- Email
- Phone
- Company 
- Created time stamp 

### Order
- Client (Foreign Key)
- Title 
- Description 
- Amount 
- Status (Pending, In progress, Completed)
- Created by (User)
- Created time stamp

## Features Breakdown 

### Dashboard
- Total clients count
- Total orders count 
- Orders by status (Pending, In progress, Completed)
- Access button to manage orders and clients

### Client Management 
- List all clients with pagination
- Search by name or company
- Add new clients
- Delete clients (admin only)

### Order management
- List all orders with pagination
- Filter by status and client
- Add new orders
- Edit orders (own orders for basic user, all orders for admin)
- Delete orders (admin only)
- Displays client name, amount and status for each order

## Default login

After creating superuser, the credentials can be used to login it at http://127.0.0.1:8000/login

## License 

This project is for educational/interview purposes

## Author

Naufal Hamlad
