# Mentor Matching

## Project Overview

This project includes:
- **Frontend**
  - Built with **Express.js** for the server-side rendering and Bootstrap for styling.
    
- **Backend**
   - **Student** and **Mentor** models, each associated with a Django `User`.
   - **Mentorship** model linking Students to Mentors.
   - **Meeting** model to log meeting instances between a Student and their Mentor.

We are using **Django REST Framework** for the API.

---

## Running the project
 - Create a file called .env in the home directory
 - Paste the following into it
      ```bash
      POSTGRES_DB=mentor_matching
      POSTGRES_USER=postgres
      POSTGRES_PASSWORD=postgres
      DB_HOST=db
      DB_PORT=5432
 - Run 'docker-compose up --build'
 - Access the backend on your browser with 'localhost:8000/admin'
 - Access the frontend on your browser with 'localhost:3000'

## Creating a backend superuser
  - This only needs to be done once
  - After running the project open another terminal
  - Run the following
      ```bash
      docker ps
  - This command shows all three running containers. Copy the CONTAINER ID for the backend container
  - Run the following pasting the CONTAINER ID
      ```bash
      docker exec -it <CONTAINER ID> bash
  - This opens a command line inside the running backend
  - Run the following
      ```bash
      python manage.py migrate
      python manage.py createsuperuser
  - Follow the instructions to create a superuser
  - Once the superuser is created, it will stay there even when restarting the docker 