# AI Resume Builder (Django)

A web app for creating professional resumes. Users log in, fill out a resume form and generate a resume from selectable templates, exportable as PDF.

## Features
- Home page, login and user dashboard
- Resume form for personal details, education, experience and skills
- Multiple resume templates (Template 1 / Template 2)
- PDF-ready resume layout
- File upload support (e.g. profile photo) via Django media storage

## Tech Stack
- Python, Django
- HTML / CSS templates, SQLite

## Project Structure
```
ai_resume_builder/
├── ai_resume_builder/   # project settings and URLs
├── resume_app/          # views, forms, templates
└── manage.py
```

## Getting Started
```bash
cd ai_resume_builder
python -m venv venv
venv\Scripts\activate          # Windows  (source venv/bin/activate on macOS/Linux)
pip install django
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/.

## Routes
| Path | Purpose |
|------|---------|
| `/` | Home |
| `/login/` | Login |
| `/dashboard/` | User dashboard |
| `/resume/` | Resume form |