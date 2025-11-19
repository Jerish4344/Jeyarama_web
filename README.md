# Jeyarama Portal

A Django-based central portal for accessing all Ramachandran and Jeyachandran company projects.

## Features

- **Project Management**: Display all company projects grouped by category (Ramachandran/Jeyachandran)
- **Search Functionality**: Search projects by name or description
- **Responsive Design**: Mobile-friendly UI built with Tailwind CSS
- **Dark/Light Mode**: Toggle between themes with local storage persistence
- **Admin Panel**: Easy project management through Django admin
- **Modern UI**: Clean, professional design with hover animations

## Project Structure

```
jeyarama_portal/
├── portal/                 # Main Django app
│   ├── models.py          # Project model definition
│   ├── views.py           # Home, Category, Search views
│   ├── admin.py           # Admin configuration
│   └── urls.py            # App URL patterns
├── templates/             # HTML templates
│   ├── base.html          # Base template with Tailwind CSS
│   └── portal/
│       ├── index.html     # Home page
│       ├── category.html  # Category filter page
│       └── search.html    # Search results page
├── static/                # Static files
│   └── images/
│       └── favicon.jpeg   # Site favicon
├── media/                 # User uploads
│   └── project_icons/     # Project icon uploads
├── jeyarama_portal/       # Project configuration
│   ├── settings.py        # Django settings
│   └── urls.py            # Main URL configuration
├── manage.py              # Django management script
└── requirements.txt       # Python dependencies
```

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

3. **Create Superuser** (for admin access):
   ```bash
   python manage.py createsuperuser
   ```

4. **Collect Static Files** (for production):
   ```bash
   python manage.py collectstatic
   ```

5. **Run Development Server**:
   ```bash
   python manage.py runserver
   ```

## URLs

- `/` - Home page with all projects
- `/projects/ramachandran/` - Ramachandran projects only
- `/projects/jeyachandran/` - Jeyachandran projects only
- `/search/?q=term` - Search results
- `/admin/` - Django admin panel

## Admin Usage

1. Access the admin panel at `/admin/`
2. Login with your superuser credentials
3. Add new projects by clicking "Add Project"
4. Fill in the project details:
   - **Name**: Project name
   - **Slug**: Auto-generated URL slug
   - **Category**: Choose Ramachandran or Jeyachandran
   - **URL**: Link to the project
   - **Description**: Optional project description
   - **Icon**: Optional project icon (uploaded to media/project_icons/)

## Production Deployment

For production deployment on jeyarama.com:

1. Set `DEBUG = False` in settings.py
2. Update `ALLOWED_HOSTS` with your domain
3. Configure a proper database (PostgreSQL/MySQL)
4. Set up a web server (nginx + gunicorn)
5. Configure SSL certificate
6. Set up static file serving

## Technical Details

- **Framework**: Django 5.2.8
- **Frontend**: Tailwind CSS (CDN)
- **Database**: SQLite (development), PostgreSQL/MySQL (production)
- **Image Processing**: Pillow for icon uploads
- **JavaScript**: Alpine.js for dark mode toggle

## License

© 2024 Jeyarama Corporation. All rights reserved.