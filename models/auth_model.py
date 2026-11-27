import re
from models.db_helpers import fetch_records


def validate_login_form(data):
    errors = {}

    email = data.get("email", "").strip()
    password = data.get("password", "")

    if not email:
        errors["email"] = "Email address is required."
    elif not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        errors["email"] = "Please enter a valid email address."

    if not password:
        errors["password"] = "Password is required."

    return errors


def authenticate_user(email, password):
    users = fetch_records(
        """
        SELECT id, name, email, password, role
        FROM users
        WHERE email = :email
        """,
        {"email": email}
    )

    if not users:
        return None

    user = users[0]

    if user["password"] == password:
        return user

    return None