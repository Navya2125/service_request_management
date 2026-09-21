from flask import Blueprint, render_template, request, redirect, url_for,flash

from models.db_helpers import fetch_records, insert_record
from models.user_model import validate_registration_form


auth = Blueprint("auth", __name__)


@auth.route("/register", methods=["GET", "POST"])
def register():

    errors = {}

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        phone_number = request.form.get("phone_number", "").strip()

        # Validate form
        errors = validate_registration_form(
            name,
            email,
            password,
            phone_number
        )

        # Check whether email already exists
        if "email" not in errors:
            existing_user = fetch_records(
                "SELECT id FROM users WHERE email = :email",
                {"email": email}
            )

            if existing_user:
                flash("An account with this email already exists.", "error")
                return redirect(url_for("auth.register"))

        # Insert new customer
        if not errors:
            insert_record(
                """
                INSERT INTO users
                (name, email, phone_number, password, role)
                VALUES
                (:name, :email, :phone_number, :password, :role)
                """,
                {
                    "name": name,
                    "email": email,
                    "phone_number": phone_number,
                    "password": password,
                    "role": "customer"
                }
            )
            flash("Account created  successful! Please sign in.", "success")

            return redirect(url_for("auth.login"))

    return render_template(
        "register.html",
        errors=errors
    )


@auth.route("/login", methods=["GET"])
def login():
    return render_template("login.html")