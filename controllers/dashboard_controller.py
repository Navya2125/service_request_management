from flask import Blueprint, session, redirect, url_for,render_template


dashboard = Blueprint("dashboard", __name__)


@dashboard.route("/service-coordinator/dashboard", methods=["GET"])
def service_coordinator_dashboard():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session.get("role") != "service_coordinator":
        return "403 Forbidden", 403

    return render_template("coordinator_dashboard.html")


@dashboard.route("/customer/dashboard", methods=["GET"])
def customer_dashboard():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session.get("role") != "customer":
        return "403 Forbidden", 403

    return render_template("customer_dashboard.html")