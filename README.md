# MarketPlace Django Project

## Overview
MarketPlace is a Django-based web application for managing products and categories. It features:
- Product and category CRUD operations
- Category and product image upload and display
- Navigation bar for easy access to all sections
- Well-defined HTML templates styled with CSS
- Media file handling for images

## Features
- Add, edit, delete, and view products and categories
- Assign products to categories
- Upload and display images for products and categories
- Confirm deletion of categories (with warning about related products)
- Responsive and modern UI

## Project Structure
```
MarketPlace/
├── aboutus/           # About Us app
├── category/          # Category app (models, views, forms, migrations)
├── contactus/         # Contact Us app
├── product/           # Product app (models, views, forms, migrations)
├── templates/         # HTML templates for all apps
│   ├── base.html      # Main layout
│   ├── category/      # Category templates
│   └── product/       # Product templates
├── media/             # Uploaded images (categories/images, etc.)
├── manage.py          # Django management script
├── db.sqlite3         # SQLite database (or PostgreSQL if configured)
└── MarketPlace/       # Project settings, URLs, wsgi/asgi
```

## Prerequisites
- Python 3.10+
- Django 5.x
- Pillow (for image uploads)
- PostgreSQL or SQLite (as configured)

## Installation
1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd MarketPlace
   ```
2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. **Install dependencies:**
   ```bash
   pip install django pillow
   ```
4. **Apply migrations:**
   ```bash
   python manage.py migrate
   ```
5. **Create a superuser (optional):**
   ```bash
   python manage.py createsuperuser
   ```
6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

## Media & Static Files
- Uploaded images are stored in the `media/` directory.
- Ensure these settings are in `settings.py`:
  ```python
  MEDIA_URL = '/media/'
  MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
  ```
- In `urls.py`, add:
  ```python
  from django.conf import settings
  from django.conf.urls.static import static
  if settings.DEBUG:
      urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
  ```

## Usage
- Access the app at `http://localhost:8000/`
- Use the navigation bar to switch between Products, Categories, About, and Contact pages.
- Add/edit categories and products, including uploading images.
- Images will be displayed in detail views and stored in `media/categories/images/`.

## Development Notes
- Use Django admin for advanced management: `python manage.py runserver` then go to `/admin/`
- Make sure to restart the server after changing media/static settings.
- For production, configure static/media file serving appropriately.


