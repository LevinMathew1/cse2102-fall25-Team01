"""Endpoints for retrieving mock user data for the Marketplace API."""

from flask import Blueprint, jsonify

users_bp = Blueprint("users", __name__)

mock_users = [
    {"id": 1, "name": "Margot Santiago", "role": "buyer"},
    {"id": 2, "name": "Jack Michaelson", "role": "seller"},
]


@users_bp.route("/", methods=["GET"])
def get_users():
    """
    Get all users
    ---
    tags:
      - Users
    responses:
      200:
        description: Returns all marketplace users
        examples:
          application/json: [
            {"id": 1, "name": "Margot Santiago", "role": "buyer"},
            {"id": 2, "name": "Jack Michaelson", "role": "seller"}
          ]
    """
    return jsonify(mock_users)

@users_bp.route("/<int:user_id>", methods=["GET"])
def get_user(user_id):
    """
    Get user by ID
    ---
    tags:
      - Users
    parameters:
      - name: user_id
        in: path
        type: integer
        required: true
        description: The ID of the user to retrieve
    responses:
      200:
        description: User found
        examples:
          application/json: {"id": 1, "name": "Margot Santiago", "role": "buyer"}
      404:
        description: User not found
        examples:
          application/json: {"error": "User not found"}
    """
    user = next((u for u in mock_users if u["id"] == user_id), None)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user)
