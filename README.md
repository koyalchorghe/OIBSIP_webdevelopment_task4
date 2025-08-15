# Login Authentication System
  # Objective
        The objective of this project is to create a simple, secure login authentication system using Python and Flask. It allows users to register with a username, full name, email, and password, agree to terms and conditions, log in, access a protected page, and log out. The system uses hashed passwords for security and a local SQLite database for data storage. Additional features include a terms and conditions page, an attractive UI with Tailwind CSS, and customizations like adding an image to the login page with layout adjustments.
        This project serves as a basic template for web-based authentication and can be extended for production use.
# Features
        User registration with full name, email, username, and password (passwords hashed for security).
        Validation for unique username/email and terms agreement checkbox.
        Login with session management.
        Protected secure page accessible only to logged-in users.
        Logout functionality.
        Terms and conditions page that opens in a new tab.
        Attractive UI with Tailwind CSS, including gradients, responsive design, and flash messages for feedback.
        Custom login page with an image on the left side, widened form, and enhanced background.

# Technologies/Tools Used

- **Programming Language** : Python 3.x
- **Web Framework** : Flask (for routing, templates, and session management)
- **Database**: SQLite (local file-based database for storing user data)
- **Security**: Werkzeug (for password hashing with generate_password_hash and check_password_hash)
- **Styling**: Tailwind CSS (via CDN for modern, responsive UI)
- **Other**: Jinja2 (Flask's template engine for dynamic HTML rendering)

# No external APIs or cloud services are used; everything is local.

 ## 🛠 Steps Performed
**Clone or Create the Project Directory:**

1. Create a directory for the project:
 mkdir login_auth_system
 cd login_auth_system

**Set Up Virtual Environment:**

1. Create and activate a virtual environment
:python -m venv venv
On Windows: venv\Scripts\activate
On macOS/Linux: source venv/bin/activate

**Install Dependencies:**

1. Install Flask and Werkzeug:
 pip install flask werkzeug

**Create Project Files:**
    Create app.py with the Flask application code (provided in the project history).
    Create a templates folder and add login.html, register.html, secure.html, and terms.html (with Tailwind CSS styling and form elements).
    Create an images folder and add your image file (e.g., acc-accsess.jpg).
    The database users.db will be created automatically on first run.


## 📂 Folder Structure

oasisinfobyteTasks/
│
└── LoginPage/
    └── login_auth_system/
        ├── templates/
        │   ├── login.html        # Login form
        │   ├── register.html     # Registration form
        │   ├── secure.html       # Protected page (only logged-in users)
        │   └── terms.html        # Terms & conditions page
        │
        ├── images/
        │   └── acc-accsess.jpg   # Image asset for UI
        │
        ├── app.py         # Main Flask backend application
        ├── users.db       # SQLite database (auto-generated after first run)
        └── venv/          # Python virtual environment

**Usage**
 # Run the Application:
  # for  example
  cd LoginPage\login_auth_sytem\venv\Scripts\activate
   python app.py

1. Activate the virtual environment and run:python app.py
2. The app will start on http://localhost:5000.


# Access the Pages:

1. Go to http://localhost:5000 (redirects to login).
2. Register a new user at /register (requires agreeing to terms; terms link opens in a new tab).
3. Log in at /login to access the secure page at /secure.
2. Logout at /logout.


# Customization:

Adjust the image, gradients, or sizes in the HTML templates as needed.
Update app.py for additional routes or features.

# To Test The Login Page follw the below steps
  - Register YourSelf
      Enter the name, valid email ,userName and password 
      accept the terms and cnditions. you can click on the terms and condtion to understand the terms and conditions
      then register yourself. once you register it will take you to the login page.
  - Login with the same userName and Password
      Enter the same userName and password to login.
      once you login it will take you to the welcome page. and it says This is a secure page only accessible to logged-in users.
      the you can logout. and it will take back you to login page
   - if you enter the wrong password or username it will show the error as
      Invalid username or password!
   -That's all about my project simple authentication login page


# Outcome
The project results in a fully functional, local web application for user authentication. Users can register securely, log in to access protected content, and view terms. The UI is modern and responsive, with a custom image on the login page, a vibrant background gradient, and a widened form for better usability. The local SQLite database (users.db) stores user data (hashed passwords, full name, email, username), ensuring privacy and ease of setup. This serves as a foundation for more complex applications, with potential extensions like email verification or deployment to a server.
For any issues or enhancements, refer to the code comments or contact the developer.
License
This project is open-source under the MIT License. Feel free to use and modify it.