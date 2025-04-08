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
 - Change the two IP variables in docker-compose.yml to match public IP of deployment machine (127.0.0.1 for localhost)
 - Create a file called .env in the home directory
 - Enter your desired passwords (these are examples)
      ```bash
      ADMIN_PASSWORD=ubykvtcehcdi
      POSTGRES_PASSWORD=nisvh8prvite
      DB_PASSWORD=edj0segoyaedbh
 - Run 'docker-compose up --build'
 - Access the backend on your browser with '34.170.92.44:8000/admin' (or whatever your IP is)
 - Access the frontend on your browser with '34.170.92.44:3000' (or whatever your IP is)

## Creating a backend superuser
 - this is done automatically when you first run docker-compose up --build
 - see .env file you created for this superuser's admin password

 ## Database Troubleshooting
 - If any changes are made to the init.sql file, you will need to remove the volumes to reload this file when building the container
 - With the container running, run docker-compose down -v
