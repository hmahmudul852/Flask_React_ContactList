from flask import Flask  # Import Flask web framework
from flask_sqlalchemy import SQLAlchemy  # Import SQLAlchemy ORM
from flask_cors import CORS  # Import CORS for cross-origin requests

app = Flask(__name__)  # Create Flask app instance
CORS(app)  # Enable CORS for the app

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///mydatabase.db"  # Set SQLite database URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False  # Disable modification tracking

db = SQLAlchemy(app)  # Create SQLAlchemy database instance
