import os
from urllib.parse import quote_plus

from flask import Flask             #task 1
from dotenv import load_dotenv      #task 1

from models import db                  #task 1
from controllers.main_controller import main     #task 1
from controllers.auth_controller import auth
from controllers.dashboard_controller import dashboard
from controllers.db_controller import db_bp     #task2


# Load environment variables from .env
load_dotenv()            #task 1

# Create Flask application
app = Flask(__name__)        #task 1

# Secret key+
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")       #task 1

# Encode MySQL password so special characters like @ work correctly
password = quote_plus(os.getenv("MYSQL_PASSWORD"))           #task 1

# MySQL database connection
app.config["SQLALCHEMY_DATABASE_URI"] = (        #task 1
    f"mysql+pymysql://"
    f"{os.getenv('MYSQL_USER')}:"
    f"{password}@"
    f"{os.getenv('MYSQL_HOST')}:"
    f"{os.getenv('MYSQL_PORT')}/"
    f"{os.getenv('MYSQL_DB')}"
)

# Disable SQLAlchemy modification tracking
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False     #task 1

# Initialize database
db.init_app(app)         #task 1

# Register blueprint
app.register_blueprint(main)          #task 1
app.register_blueprint(db_bp)        #task 2
app.register_blueprint(auth)
app.register_blueprint(dashboard)

# Run Flask application
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=int(os.getenv("PORT", 5001)),
        debug=True
    )