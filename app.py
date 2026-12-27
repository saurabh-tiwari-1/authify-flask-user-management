
import os

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from database import get_db_connection

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)


# Load local environment variables before application configuration.
from dotenv import load_dotenv

load_dotenv()

# Initialize Flask application.
app = Flask(__name__)

# Do not fall back to a predictable signing key. Without this value, Flask
# sessions cannot be trusted, so fail fast instead of silently using a default.
secret_key = os.getenv("SECRET_KEY")
if not secret_key:
    raise RuntimeError(
        "SECRET_KEY is not configured. Set it in the environment or .env file."
    )

app.config.update(
    SECRET_KEY=secret_key,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.getenv(
        "SESSION_COOKIE_SECURE", "0"
    ).strip().lower() in {"1", "true", "yes"},
)


# -----------------------------------
# HOME ROUTE
# -----------------------------------

@app.route("/")
def home():
    return redirect(url_for("login"))


# -----------------------------------
# REGISTRATION ROUTE
# -----------------------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        # Basic validation
        if not username or not email or not password:
            flash("All fields are required!")
            return redirect(url_for("register"))

        if len(password) < 8:
            flash("Password must contain at least 8 characters!")
            return redirect(url_for("register"))

        # Hash password
        hashed_password = generate_password_hash(password)

        connection = get_db_connection()

        if connection:

            cursor = connection.cursor()

            query = """
                INSERT INTO users (username, email, password)
                VALUES (%s, %s, %s)
            """

            try:

                cursor.execute(
                    query,
                    (username, email, hashed_password)
                )

                connection.commit()

                flash("Registration successful! Please login.")

                return redirect(url_for("login"))

            except Exception as e:

                connection.rollback()

                print("Registration Error:", e)

                flash("Registration failed. Email may already exist.")

            finally:

                cursor.close()
                connection.close()

        else:

            flash("Database connection failed!")

    return render_template("register.html")


# -----------------------------------
# LOGIN ROUTE
# -----------------------------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        connection = get_db_connection()

        if connection:

            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT id, username, email, password
                FROM users
                WHERE email = %s
            """

            try:

                cursor.execute(query, (email,))

                user = cursor.fetchone()

                if user and check_password_hash(
                    user["password"], password
                ):

                    session.clear()

                    session["user_id"] = user["id"]
                    session["username"] = user["username"]

                    return redirect(url_for("dashboard"))

                else:

                    flash("Invalid email or password!")

            except Exception as e:

                print("Login Error:", e)

                flash("Something went wrong. Please try again.")

            finally:

                cursor.close()
                connection.close()

        else:

            flash("Database connection failed!")

    return render_template("login.html")


# -----------------------------------
# DASHBOARD ROUTE
# -----------------------------------

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:

        flash("Please login first!")

        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        username=session.get("username")
    )


# -----------------------------------
# LOGOUT ROUTE
# -----------------------------------

@app.route("/logout")
def logout():

    session.clear()

    flash("You have been logged out successfully!")

    return redirect(url_for("login"))


# -----------------------------------
# RUN APPLICATION
# -----------------------------------

if __name__ == "__main__":

    app.run(debug=True)
