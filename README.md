# Library Management System (`LibrarySystem`)

A web-based Library Management System built with **Python**, **Flask**, and **SQLite**, featuring separate **Admin** and **Customer** portals to manage book inventory, borrowing history, and user accounts.

---

## Features

### Authentication & Account Management
- Role-based login and registration for **Admins** and **Customers**.
- Password visibility toggle on authentication forms.
- Password reset functionality for user accounts.

### Admin Portal (`dashboard.html`)
- View and manage the full library catalog and book availability status.
- Add new books and remove existing books from inventory.
- Track issued books, returns, and member borrowing records.

### Customer Portal (`customer_portal.html`)
- Browse available books and check real-time status.
- View personal borrowing and return history.

---

## Tech Stack

- **Backend:** Python, Flask
- **Database:** SQLite (`library.db`)
- **Frontend:** HTML5, CSS3 (`static/style.css`)
- **Deployment:** GitHub & PythonAnywhere

---

## Project Structure

```text
LibrarySystem/
├── app.py                  # Main Flask application, routes, and database logic
├── library.db              # SQLite database for users, books, and issue records
├── static/
│   └── style.css           # Custom styling, background imagery, and navigation layout
└── templates/
    ├── login.html          # User login page with password visibility toggle
    ├── signup.html         # New user registration page
    ├── dashboard.html      # Admin dashboard for inventory and issue management
    └── customer_portal.html # Customer view for browsing and borrowing history
