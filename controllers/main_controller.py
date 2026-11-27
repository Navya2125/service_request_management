from flask import Blueprint,session,redirect,url_for   #task 1



main = Blueprint("main", __name__)   #task 1


@main.route("/", methods=["GET"])    #task 1
def home():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session["role"] == "service_coordinator":
        return redirect(url_for("dashboard.service_coordinator_dashboard"))

    if session["role"] == "customer":
        return redirect(url_for("dashboard.customer_dashboard"))

    session.clear()
    return redirect(url_for("auth.login"))


