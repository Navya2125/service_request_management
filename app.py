import os
from urllib.parse import quote_plus

from flask import Flask
from dotenv import load_dotenv

from models import db
from controllers.main_controller import main
from controllers.auth_controller import auth


# Load environment variables from .env
load_dotenv()

# Create Flask application
app = Flask(__name__)

# Secret key
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

# Encode MySQL password so special characters like @ work correctly
password = quote_plus(os.getenv("MYSQL_PASSWORD"))

# MySQL database connection
app.config["SQLALCHEMY_DATABASE_URI"] = (
    f"mysql+pymysql://"
    f"{os.getenv('MYSQL_USER')}:"
    f"{password}@"
    f"{os.getenv('MYSQL_HOST')}:"
    f"{os.getenv('MYSQL_PORT')}/"
    f"{os.getenv('MYSQL_DB')}"
)

# Disable SQLAlchemy modification tracking
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize database
db.init_app(app)

# Register blueprint
app.register_blueprint(main)
app.register_blueprint(auth)


# Run Flask application
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=int(os.getenv("PORT", 5001)),
        debug=True
    )