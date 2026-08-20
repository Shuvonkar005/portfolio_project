# My Django Portfolio

A personal portfolio website built with Django, HTML, and CSS as a beginner
project to practice the core Django flow: **Model → View → URL → Template**.

## Description

The site has a homepage with a short intro and skills, a Projects page that
lists projects pulled from the database, individual project detail pages,
an About page, and a contact section — all manageable through the Django
Admin Panel.

## Features

- **Home page** — name, profile photo, short intro, skills list, nav menu
- **Projects page** (`/projects/`) — all projects displayed as cards, pulled from the database
- **Project detail page** (`/projects/<id>/`) — full info for a single project
- **About page** 
- **Contact section** — email, GitHub, LinkedIn links
- **Project images**  — optional image per project, with a placeholder fallback
- **GitHub button**  — links out to each project's repo
- **Django Admin** — add, edit, delete projects without touching code
- Responsive navbar, project cards, buttons, and footer built with custom CSS

## Technologies Used

- Python 3
- Django 5.2.17 
- SQLite (default Django database)
- Pillow Pillow==12.1.1
- HTML5 & CSS3 

## Project Structure

```
portfolio_project/
├── manage.py
├── requirements.txt
├── db.sqlite3                  # created after running migrate
├── portfolio_project/          # project-level settings & URLs
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── portfolio/                  # the app
│   ├── models.py               # Project model
│   ├── views.py                # home, about, project_list, project_detail
│   ├── urls.py                 # app routes
│   ├── admin.py                # admin registration
│   ├── templates/portfolio/    # base.html, home.html, projects.html,
│   │                           # project_detail.html, about.html
│   └── static/portfolio/
│       ├── css/style.css
│       └── images/             # profile.jpg, placeholder.png
└── media/project_images/       # uploaded project images (created at runtime)
```

## Installation / Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Shuvonkar005/portfolio_project
   cd <your-repo-name>/portfolio_project
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate       # Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create an admin (superuser) account**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Open the site**
   - Site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/ — log in and add projects
     from here (title, description, technology, GitHub link, optional image)




