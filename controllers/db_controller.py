from flask import Blueprint
from sqlalchemy import text
from models import db

db_bp = Blueprint("db", __name__)

@db_bp.route("/test-db", methods=["GET"])
def test_db():
    try:
        with db.engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"status": "success", "message": "Database Connected"}, 200
    except Exception as e:
        db.session.rollback()
        return {
            "status": "error",
            "message": "Database Connection Failed",
            "detail": str(e)
        }, 500