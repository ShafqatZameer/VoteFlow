# VoteFlow
A Django-based voting application with user registration and authentication.

## Features
- ✅ User Registration with Custom Fields (Full Name, Email, City, NA No, Phone Number)
- ✅ Beautiful, responsive registration form design
- ✅ Custom User Model with voter-specific fields
- ✅ Password strength indicator
- ✅ Form validation
- ✅ Django admin integration

## Project Structure

```
VoteFlow/
├── voteFlow/                    # Django project directory
│   ├── accounts/                # User accounts app
│   │   ├── migrations/          # Database migrations
│   │   ├── admin.py            # Admin configuration
│   │   ├── forms.py            # Registration forms
│   │   ├── models.py           # CustomUser model
│   │   ├── urls.py             # App URL routing
│   │   └── views.py            # View functions
│   ├── static/                  # Static files (following Django hierarchy)
│   │   ├── css/
│   │   │   └── style.css       # Main stylesheet
│   │   ├── images/
│   │   │   └── VoteFlowLogo.png # Application logo
│   │   └── js/
│   │       └── register.js     # Registration form JavaScript
│   ├── templates/               # HTML templates
│   │   ├── accounts/
│   │   │   ├── register.html   # Registration page
│   │   │   └── signin.html     # Sign-in page
│   │   ├── base.html           # Base template
│   │   └── home.html           # Home page
│   ├── voteFlow/               # Project settings
│   │   ├── settings.py         # Django settings
│   │   ├── urls.py             # Main URL routing
│   │   └── wsgi.py             # WSGI configuration
│   ├── db.sqlite3              # SQLite database
│   └── manage.py               # Django management script
└── VoteFlowLogo.png            # Original logo file

```

## Setup Instructions

### 1. Install Dependencies
```bash
pip install django
```

### 2. Run Migrations
```bash
cd voteFlow
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 4. Run Development Server
```bash
python manage.py runserver
```

### 5. Access the Application
- Registration Page: http://127.0.0.1:8000/accounts/register/
- Sign In Page: http://127.0.0.1:8000/accounts/signin/
- Admin Panel: http://127.0.0.1:8000/admin/
- Home Page: http://127.0.0.1:8000/

## Custom User Model Fields
- **Full Name**: User's complete name
- **Email**: Unique email address (used for login)
- **City**: User's city
- **NA No**: National Assembly number
- **Phone Number**: Unique phone number (as per voter ID card)
- **Password**: Secure password with strength indicator

## Technologies Used
- **Django 6.0**: Web framework
- **SQLite**: Database
- **HTML/CSS**: Frontend design
- **JavaScript**: Form interactivity and validation

## Design Features
- 🎨 Modern, clean UI with gradient background
- 📱 Responsive design for all screen sizes
- 🔒 Password strength indicator
- ✅ Real-time form validation
- 🎯 User-friendly error messages
- 📝 Placeholder text for better UX

## Django Project Hierarchy
The project follows Django's best practices:
- **Static files**: `voteFlow/static/` (css, js, images)
- **Templates**: `voteFlow/templates/` (HTML files)
- **Apps**: `voteFlow/accounts/` (modular app structure)
- **Settings**: Configured in `voteFlow/voteFlow/settings.py`

## Next Steps
- [ ] Implement sign-in functionality
- [ ] Add password reset feature
- [ ] Create voting pages
- [ ] Add email verification
- [ ] Implement user dashboard

