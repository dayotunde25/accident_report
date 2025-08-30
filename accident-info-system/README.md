# Accident Information Management System (i-Report)

This project is a comprehensive, production-ready Accident Information Management System with i-Report facilities, built using Flask and SQLite. It provides a modular, secure, and well-documented platform following the MVC architecture.

## Features

*   **Citizen Reporting (i-Report):** Citizens can register and submit detailed accident reports, including location, description, severity, and media uploads (photos/videos).
*   **Role-Based Access Control:** The system supports four distinct user roles:
    *   **Citizen:** Can report accidents.
    *   **Police/FRSC:** Can view and manage accident reports, updating their status.
    *   **Hospital:** Can be notified of accidents (victim management can be added).
    *   **Admin:** Has full oversight, including user management and access to the analytics dashboard.
*   **Accident Management:** Authorized officials can verify or reject submitted reports, changing their status from `pending` to `verified` or `false`.
*   **Automated Notifications:** The system automatically sends asynchronous Email and SMS alerts to all registered police and hospital personnel upon the submission of a new report.
*   **Analytics Dashboard:** A secure dashboard for administrators provides at-a-glance statistics on accident data, including charts for accidents by cause and severity.
*   **User Management:** Admins can view a list of all users and delete users from the system.

## Tech Stack

*   **Backend:** Python, Flask
*   **Database:** SQLite (easily upgradable)
*   **Frontend:** HTML5, Bootstrap 5, Chart.js
*   **Core Libraries:**
    *   Flask-SQLAlchemy (ORM)
    *   Flask-Login (Authentication)
    *   Flask-WTF (Forms & CSRF Protection)
    *   Flask-Mail (Email Notifications)
    *   Werkzeug (Password Hashing)
    *   Requests (for SMS API)
*   **Testing:** Pytest

## Setup and Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd accident-info-system
```

### 2. Create and Activate a Virtual Environment
It is highly recommended to use a virtual environment to manage dependencies.

**For Unix/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**For Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

### 3. Install Dependencies
Install all the required packages from the `requirements.txt` file.
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
The application uses environment variables for configuration. Copy the example file and fill in your details.
```bash
cp .env.example .env
```
Now, edit the `.env` file with your specific configurations for the database, email server (e.g., Gmail), and API keys for SMS services like Termii.

**Example `.env`:**
```
SECRET_KEY=a-very-secret-key-that-is-long-and-random
FLASK_APP=run.py
FLASK_ENV=development

# Email (Example using Gmail)
MAIL_SERVER=smtp.googlemail.com
MAIL_PORT=587
MAIL_USE_TLS=1
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-gmail-app-password
MAIL_DEFAULT_SENDER="Your Name <your-email@gmail.com>"

# SMS (Termii)
TERMII_API_KEY=your-termii-api-key
TERMII_SENDER_ID=YourSenderID
```

## How to Run

### 1. Run the Application
With your environment configured, you can run the application using the Flask CLI:
```bash
flask run
```
The application will start, and on the first run, it will automatically create the `app.db` SQLite database file with all the necessary tables.

The application will be available at `http://127.0.0.1:5000`.

### 2. Run the Tests
To verify that all features are working correctly, you can run the automated test suite:
```bash
PYTHONPATH=. pytest
```

This will discover and run all tests in the `tests/` directory, providing a summary of the results.
