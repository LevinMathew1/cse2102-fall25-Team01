"""Main Flask application entry point for the Marketplace API."""

from flask import Flask, jsonify
from flask_cors import CORS
from flasgger import Swagger
from backend.items import items_bp
from backend.users import users_bp
from backend.messages import messages_bp


app = Flask(__name__)
CORS(app)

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
swagger = Swagger(app, template=swagger_template)

app.register_blueprint(items_bp, url_prefix="/items")
app.register_blueprint(users_bp, url_prefix="/users")
app.register_blueprint(messages_bp, url_prefix="/messages")


@app.route("/", methods=["GET"])
def home():
    """Root endpoint returning API status and link to Swagger UI."""
    return jsonify({
        "message": "Marketplace API running with mock data",
        "swagger_url": "http://127.0.0.1:5001/apidocs/"
    })

@app.route("/db-status", methods=["GET"])
def db_status():
    """Check SQLite database connectivity."""
    import sqlite3
    try:
        conn = sqlite3.connect("backend/database.db")
        conn.execute("SELECT 1")
        conn.close()
        return jsonify({"database": "connected"}), 200
    except Exception as e:
        return jsonify({"database": "error", "details": str(e)}), 500



if __name__ == "__main__":
    app.run(debug=True, port=5001)

