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
        "swagger_url": "http://127.0.0.1:5000/apidocs/"
    })


if __name__ == "__main__":
    app.run(debug=True)
