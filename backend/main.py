"""Main Flask application entry point for the Marketplace API."""

import sqlite3
from flask import Flask, jsonify
from flask_cors import CORS
from flasgger import Swagger
from backend.items import items_bp
from backend.users import users_bp
from backend.messages import messages_bp

# Initialize Flask
app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

# Swagger configuration
swagger_template = {
    "info": {
        "title": "Marketplace API",
        "description": "Flask API for Marketplace (Milestone #5)",
        "version": "1.0.0",
    },
    "host": "localhost:5000",
    "basePath": "/",
    "schemes": ["http"],
}

# Register Blueprints first (important for Flasgger route discovery)
app.register_blueprint(items_bp, url_prefix="/items")
app.register_blueprint(users_bp, url_prefix="/users")
app.register_blueprint(messages_bp, url_prefix="/messages")

# Initialize Swagger after blueprints
swagger = Swagger(app, template=swagger_template)


@app.route("/", methods=["GET"])
def home():
    """Root endpoint returning API status and Swagger link."""
    return jsonify({
        "message": "Marketplace API running with mock data",
        "swagger_url": "http://127.0.0.1:5000/apidocs/"
    })


@app.route("/db-status", methods=["GET"])
def db_status():
    """
    Check database connection
    ---
    tags:
      - System
    responses:
      200:
        description: Database connection successful
      500:
        description: Database connection failed
    """
    try:
        conn = sqlite3.connect("backend/database.db")
        conn.execute("SELECT name FROM sqlite_master WHERE type='table';")
        conn.close()
        return jsonify({"database": "connected"}), 200
    except sqlite3.Error:
        return jsonify({"database": "error"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

