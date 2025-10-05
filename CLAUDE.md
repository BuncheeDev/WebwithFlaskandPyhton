# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Flask web application project demonstrating core Flask concepts including:
- Template rendering with Jinja2
- URL routing with parameters
- Session and cookie handling
- JSON API endpoints
- Form handling
- MySQL database integration (optional)

## Common Commands

### Setup and Installation
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (Unix/macOS)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Development
```bash
# Run the Flask development server
flask run
# or
python app.py

# Run with debug mode
flask run --debug
```

### Testing
```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_specific.py

# Run with coverage
pytest --cov=app tests/
```

## Architecture Notes

### Project Structure
```
WebwithFlaskandPyhton/
├── app.py                    # Main Flask application with all routes
├── requirements.txt          # Python dependencies
├── templates/                # Jinja2 HTML templates
│   ├── index.html           # Home page with examples
│   └── blog_post.html       # Blog post example
└── static/                   # Static files (CSS, images)
    ├── base.css             # Main stylesheet
    └── logo.png.txt         # Logo placeholder (replace with actual PNG)
```

### Key Routes in app.py
- `/` - Home page with template rendering example
- `/blog` - Blog post page
- `/user/<name>/<int:age>` - Dynamic URL routing example
- `/set-cookie` - Cookie handling example
- `/login-success` - Session handling example
- `/api/data` - JSON API endpoint
- `/submit` - Form handling with POST method

### MySQL Database Integration
The app.py file includes commented-out MySQL configuration. To enable:
1. Install MySQL locally or set up a database server
2. Uncomment the MySQL configuration lines in app.py
3. Create a database matching the configuration
4. Uncomment database operations in the `/submit` route

### Template Variables
Flask uses Jinja2 templating. Variables are passed from routes using `render_template()`:
- Use `{{ variable }}` to output variables
- Use `{% for item in list %}` for loops
- Use `{% if condition %}` for conditionals
- Use `url_for('static', filename='...')` for static file URLs

### Session Configuration
Sessions require a SECRET_KEY set in app.config. Change the default secret key in production.
