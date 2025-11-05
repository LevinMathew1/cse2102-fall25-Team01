"""Main Flask application entry point for the Marketplace API."""

import sqlite3
from flask import Flask, jsonify
from flask_cors import CORS
from flasgger import Swagger
from backend.items import items_bp
from backend.users import users_bp
from backend.messages import messages_bp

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

# Health check (for CI readiness)
@app.route("/health", methods=["GET"])
def health():
    """Simple health check endpoint for CI to verify the API is running."""
    return jsonify({"status": "ok"}), 200

# Root route required by test_home_route_http
@app.route("/", methods=["GET"])
def home():
    """Root endpoint returning API status and Swagger link."""
    return jsonify({
        "message": "Marketplace API running with database connection",
        "swagger_url": "http://127.0.0.1:5000/apidocs/"
    })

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

# Run on port 5000 (required by CI)
if __name__ == "__main__":
    app.run(debug=True, port=5000)
