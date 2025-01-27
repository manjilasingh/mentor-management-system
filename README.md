# Mentor Matching

## Project Overview

This project includes:
- **Backend**
- - **Student** and **Mentor** models, each associated with a Django `User`.
- - **Mentorship** model linking Students to Mentors.
- - **Meeting** model to log meeting instances between a Student and their Mentor.

We are using **Django REST Framework** for the API.

---

## Prerequisites

- **Python 3.8+** (recommended)
- **pip** (Python package installer)
- **virtualenv** (optional, but recommended for project isolation)

---

## Setup & Installation

1. **Clone the Repository**  
   ```bash
   git clone https://github.com/YourUsername/mentor-matching.git
   cd mentor-matching

2. **Create and Activate a Virtual Environment (recommended)**
    ```bash
    # On Mac/Linux:
    python3 -m venv venv
    source venv/bin/activate

    # On Windows:
    python -m venv venv
    venv\Scripts\activate

3. Install Dependencies
    ```bash
    pip install django djangorestframework

## Database Migrations
    ```bash
    cd backend
    python manage.py makemigrations
    python manage.py migrate

## Creating a Superuser
    ```bash
    python manage.py createsuperuser

Follow the instructions to create a superuser with your credentials.
The superuser will be stored only on your local system.

## Running the Development Server
    ```bash 
    python manage.py runserver

## API Endpoints

The relevant API endpoints are (assuming default URLs):

| Endpoint                  | Description                              | Methods           |
|---------------------------|------------------------------------------|-------------------|
| `/api/mentorships/`      | View, create, update, delete mentorships | `GET, POST, PUT, DELETE` |
| `/api/meetings/`         | View, create, update, delete meetings    | `GET, POST, PUT, DELETE` |

> Note: Depending on your permission settings, you may need to log in (e.g., via session auth or token/JWT) to use these endpoints.

---

## Admin Panel

Access the Django Admin panel at: http://127.0.0.1:8000/admin/


- Log in with the superuser credentials you created.
- From here, you can manually create `User`, `Student`, `Mentor`, `Mentorship`, and `Meeting` records.

---

## Additional Notes

- **Customize Permissions**: By default, the `MentorshipViewSet` and `MeetingViewSet` are restricted to authenticated users (`IsAuthenticated`). Modify these to match your app’s requirements.
- **JWT Authentication**: For production, consider using [djangorestframework-simplejwt](https://github.com/jazzband/djangorestframework-simplejwt) for token-based auth.
- **Production Settings**: Remember to configure settings like `ALLOWED_HOSTS`, database credentials, and static files for production deployment.
