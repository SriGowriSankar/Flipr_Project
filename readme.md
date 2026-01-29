# Flipr Full Stack Application

This project is a full stack web application developed as part of the Flipr Placement Drive task.  
It includes a Landing Page for users and an Admin Panel for managing data. The frontend and backend are fully connected, and all data is handled dynamically through APIs.

---

## 1. My Approach

I followed a simple and structured approach to build this application:

- Designed a REST API using Flask to handle backend operations.
- Created separate API endpoints for:
  - Projects
  - Clients
  - Contact Form
  - Newsletter Subscription
- Used SQLite as the database because it is lightweight, easy to configure, and suitable for small-scale applications.
- Built the frontend using HTML, CSS, and JavaScript to keep the UI clean and responsive.
- Connected frontend and backend using the Fetch API.
- Served the frontend from Flask itself so the entire application runs under a single URL.
- Deployed the complete application on Render so it can be accessed online.
- Structured the code in a modular way so it can be easily extended or upgraded later.

Architecture:


---

## 2. Technologies Used

Backend:
- Python  
- Flask  
- Flask-CORS  
- SQLite3  
- Gunicorn  

Frontend:
- HTML  
- CSS  
- JavaScript  

Deployment & Tools:
- Git and GitHub (version control)
- Render (cloud deployment)
- VS Code (development environment)

---

## 3. Steps to Run the Project Locally

### Step 1: Clone the Repository
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name

### Step 2: Create a Virtual Environment
python -m venv venv


Activate the environment:

Windows:

venv\Scripts\activate


Mac/Linux:

source venv/bin/activate

### Step 3: Install Dependencies
pip install -r requirements.txt

### Step 4: Run the Application
python app.py


The application will start at:

http://127.0.0.1:5000

### Step 5: Access the Application

Landing Page:

http://127.0.0.1:5000/


Admin Panel:

http://127.0.0.1:5000/admin


From the Admin Panel:

Add Projects

Add Clients

View Contact Form submissions

View Newsletter subscribers

The Landing Page dynamically displays:

Projects

Clients

Contact Form

Newsletter Subscription
