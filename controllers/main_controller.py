from flask import Blueprint

from models.db_helpers import fetch_records


main = Blueprint("main", __name__)


@main.route("/", methods=["GET"])
def home():
    return "Service Request Management System", 200


@main.route("/test-db", methods=["GET"])
def test_db():
    result = fetch_records("SELECT 1 AS test")
    return {"status": "success", "data": result}, 200