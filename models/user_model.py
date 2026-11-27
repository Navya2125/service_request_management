import re

from models.db_helpers import fetch_records

def validate_registration_form(name, email, password, phone_number):
    errors = {}

    # Validate full name
    if not name or not name.strip():
        errors["name"] = "Full name is required."
    elif not re.match(r"^[A-Za-z ]+$", name.strip()):
        errors["name"] = "Full name can contain only letters and spaces."

    # Validate email
    if not email or not email.strip():
        errors["email"] = "Email address is required."
    elif not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        errors["email"] = "Please enter a valid email address."

    # Validate password
    if not password:
        errors["password"] = "Password is required."
    elif len(password) < 6:
        errors["password"] = "Password must be at least 6 characters."

    # Validate phone number
    if not phone_number or not phone_number.strip():
        errors["phone_number"] = "Phone number is required."
    elif not re.match(r"^[0-9]{10}$", phone_number.strip()):
        errors["phone_number"] = "Phone number must contain exactly 10 digits."
    return errors

def get_user_by_email(email):
    users = fetch_records(
        """
        SELECT id, name, email, phone_number, password, role
        FROM users
        WHERE email = :email
        """,
        {"email": email}
    )

    if users:
        return users[0]

    return None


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


def verify_user(email, password):
    user = get_user_by_email(email)

    if user and user["password"] == password:
        return user

    return None