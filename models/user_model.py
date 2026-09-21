import re


def validate_registration_form(name, email, password, phone_number):
    errors = {}

    # Validate full name
    if not name or not name.strip():
        errors["name"] = "Full name is required."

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

    return errors