from flask import Flask, jsonify
from flask_cors import CORS
from flasgger import Swagger
from items import items_bp
from users import users_bp
from messages import messages_bp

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

# register all blueprints
app.register_blueprint(items_bp, url_prefix="/items")
app.register_blueprint(users_bp, url_prefix="/users")
app.register_blueprint(messages_bp, url_prefix="/messages")  # ✅ added

@app.route("/", methods=["GET"])
@app.route("/", methods=["GET"])
def home():
    """
    API Home
    ---
    tags:
      - Home
    responses:
      200:
        description: Welcome message with link to Swagger docs
        examples:
          application/json: {"message": "Marketplace API running with mock data", "swagger_url": "http://127.0.0.1:5000/apidocs/"}
    """
    return jsonify({
        "message": "Marketplace API running with mock data",
        "swagger_url": "http://127.0.0.1:5000/apidocs/"
    })

if __name__ == "__main__":
    app.run(debug=True)
