# Flask Authentication App

A robust Flask application featuring user authentication (registration, login, logout) and a protected dashboard. Built with Flask, SQLAlchemy, and Flask-Login.

## Features

- **User Authentication**: Secure registration and login functionality.
- **Session Management**: User sessions managed via Flask-Login.
- **Password Security**: Passwords hashed using Bcrypt.
- **Protected Routes**: Dashboard accessible only to authenticated users.
- **Database**: SQLite database for data persistence.

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd antigravity
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Run the application**:
   ```bash
   python run.py
   ```
   The application will start on `http://127.0.0.1:5000/`.

2. **Default Admin User**:
   On the first run, the application automatically creates an admin user:
   - **Username**: `admin`
   - **Password**: `admin`

3. **Accessing the Dashboard**:
   - Go to `http://127.0.0.1:5000/login` to log in.
   - Once logged in, you will be redirected to the dashboard.

## Testing

This project uses `pytest` for unit testing.

1. **Run tests**:
   ```bash
   python -m pytest
   ```

## Project Structure

- `app/`: Application source code (routes, models, templates, static).
- `tests/`: Unit tests and fixtures.
- `run.py`: Entry point for the application.
- `requirements.txt`: Python dependencies.
