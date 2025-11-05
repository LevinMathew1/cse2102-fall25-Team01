# pylint: disable=import-error
"""Main Flask application entry point for the Marketplace API."""

import sqlite3
from flask import Flask, jsonify
from flask_cors import CORS
from flasgger import Swagger
from items import items_bp
from users import users_bp
from messages import messages_bp


app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

# Swagger configuration
swagger_template = {
    "info": {
        "title": "Marketplace API",
        "description": "Flask API for Marketplace (Milestone #5)",
        "version": "1.0.0",
    },
    "host": "localhost:5000",  # must match CI test port
    "basePath": "/",
    "schemes": ["http"],
}
swagger = Swagger(app, template=swagger_template)

# Register blueprints
app.register_blueprint(items_bp, url_prefix="/items")
app.register_blueprint(users_bp, url_prefix="/users")
app.register_blueprint(messages_bp, url_prefix="/messages")


# Root route required by test_home_route_http
@app.route("/", methods=["GET"])
def home():
    """Root endpoint returning API status and Swagger link."""
    return jsonify({
        "message": "Marketplace API running with mock data",
        "swagger_url": "/apidocs/"
    }), 200


@app.route("/health", methods=["GET"])
def health_check():
    """Simple health check endpoint for CI/CD readiness probe."""
    return jsonify({"status": "ok"}), 200


# Database connectivity route
@app.route("/db-status", methods=["GET"])
def db_status():
    """Verify SQLite database connection."""
    try:
        conn = sqlite3.connect("backend/database.db")
        conn.execute("SELECT name FROM sqlite_master WHERE type='table';")
        conn.close()
        return jsonify({"database": "connected"}), 200
    except sqlite3.Error:
        return jsonify({"database": "error"}), 500


# Run on all interfaces (required by CI runner)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
