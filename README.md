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
 - Change the two IP variables in docker-compose.yml to match public IP of deployment machine (127.0.0.1 in this example)
 - Create a file called .env in the home directory
 - Enter your desired passwords (these are examples)
      ```bash
      ADMIN_PASSWORD=secure_password_1
      POSTGRES_PASSWORD=secure_password_2
      DB_PASSWORD=secure_password_2
 - POSTGRES_PASSWORD and DB_PASSWORD must match! POSTGRES_PASSWORD is the password the database accepts and DB_PASSWORD is the password is the password the backend tries to use to access that database.
 - Run 'docker-compose up --build'
 - Access the backend on your browser with '127.0.0.1:8000/admin' (or whatever your IP is)
 - Access the frontend on your browser with '127.0.0.1:3000' (or whatever your IP is)

## Creating a backend superuser
 - this is done automatically when you first run docker-compose up --build
 - see .env file you created for this superuser's admin password. This is used to access Django admin.

 ## Database Troubleshooting
 - If any changes are made to the init.sql file, you will need to remove the volumes to reload this file when building the container
 - With the container running, run docker-compose down -v
