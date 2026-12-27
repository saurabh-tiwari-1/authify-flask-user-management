# Authify Flask User Management

A Flask + MySQL user-registration and authentication project. It supports account registration, password hashing, login, session-based dashboard access, and logout.

## Stack

- Python 3
- Flask
- MySQL
- `mysql-connector-python`
- Werkzeug password hashing
- `python-dotenv` for local environment configuration

## Setup

### 1. Clone and enter the repository

```bash
git clone https://github.com/saurabh-tiwari-1/authify-flask-user-management.git
cd authify-flask-user-management
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure MySQL

Create a database and a `users` table with the columns used by the application:

```sql
CREATE DATABASE IF NOT EXISTS flask_login_db;
USE flask_login_db;

CREATE TABLE IF NOT EXISTS users (
    id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(80) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL
);
```

### 5. Configure environment variables

Copy `.env.example` to `.env` and fill in your local MySQL credentials.

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_user
DB_PASSWORD=your_mysql_password
DB_NAME=flask_login_db
SECRET_KEY=your_long_random_secret
SESSION_COOKIE_SECURE=0
```

Generate a random session key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

For an HTTPS production deployment, set `SESSION_COOKIE_SECURE=1` in the hosting environment. Never commit `.env` or paste secrets into issues and pull requests.

### 6. Run the application

```bash
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000).

## Main routes

| Route | Purpose |
|---|---|
| `/` | Redirects to login |
| `/register` | Create a user account |
| `/login` | Authenticate an existing user |
| `/dashboard` | Authenticated user dashboard |
| `/logout` | Clear the current session |

## Security notes

- Passwords are stored as Werkzeug password hashes, not plaintext.
- Database credentials are read from environment variables.
- The Flask session signing key is required at startup.
- Session cookies use HTTP-only and SameSite=Lax settings.
- Use HTTPS and set `SESSION_COOKIE_SECURE=1` in production.
- Use a least-privilege MySQL account rather than the database root account.
- Rotate any database credentials that were previously committed to Git history.

## Developer

Saurabh Tiwari  
[GitHub](https://github.com/saurabh-tiwari-1)
