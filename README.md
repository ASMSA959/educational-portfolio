# Educational Portfolio & Resource Sharing Platform

A Django-based web application for educators to manage their portfolio, share educational resources, and interact with students.

## Features

- **Profile Management**
  - Customizable educator profile
  - Professional information display
  - Contact information

- **Blog System**
  - Create and manage blog posts
  - Categorize posts
  - Rich text editing
  - Featured images

- **Resource Sharing**
  - Course management
  - Upload and share lecture materials
  - Assignment creation and management
  - Different resource types (slides, documents, videos)

- **User Management**
  - User authentication
  - Role-based access control
  - Profile customization

## Technology Stack

- Python 3.x
- Django 5.2.4
- Bootstrap 5
- SQLite (default database)
- Font Awesome icons

## Installation

1. Clone the repository
```bash
git clone [repository-url]
cd [repository-name]
```

2. Create and activate virtual environment
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Configure environment variables
- Create a `.env` file in the project root
- Add your email settings and secret key

5. Run migrations
```bash
python manage.py migrate
```

6. Create superuser
```bash
python manage.py createsuperuser
```

7. Run the development server
```bash
python manage.py runserver
```

## Usage

1. Access the admin panel at `/admin`
2. Create your profile and customize settings
3. Start adding courses and resources
4. Create blog posts to share your thoughts

## Configuration

Update the following in `settings.py`:

1. Email settings
```python
EMAIL_HOST_USER = 'your.email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-specific-password'
```

2. Set `DEBUG = False` in production

## Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Authors

- Shakil Ahamed
