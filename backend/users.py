"""Endpoints for managing marketplace users using SQLite database."""

import sqlite3
from flask import Blueprint, jsonify, request

users_bp = Blueprint("users", __name__)
DB_PATH = "backend/database.db"


# Helper: connect to database
def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@users_bp.route("/", methods=["GET"])
def get_all_users():
    """
    Get all users
    ---
    tags:
      - Users
    responses:
      200:
        description: Returns all users in the system
    """
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM users").fetchall()
    conn.close()

    users = [dict(row) for row in rows]
    return jsonify(users), 200


@users_bp.route("/<int:user_id>", methods=["GET"])
def get_user(user_id):
    """
    Get a specific user by ID
    ---
    tags:
      - Users
    parameters:
      - name: user_id
        in: path
        type: integer
        required: true
        description: ID of the user to retrieve
    responses:
      200:
        description: User found
      404:
        description: User not found
    """
    conn = get_db_connection()
    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    conn.close()

    if row is None:
        return jsonify({"error": "User not found"}), 404

    return jsonify(dict(row)), 200


@users_bp.route("/", methods=["POST"])
def create_user():
    """
    Create a new user
    ---
    tags:
      - Users
    parameters:
      - name: body
        in: body
        required: true
        schema:
          id: User
          required:
            - name
            - role
          properties:
            name:
              type: string
              example: "Jessica Parker"
            role:
              type: string
              example: "seller"
    responses:
      201:
        description: User created successfully
    """
    data = request.get_json()
    name = data.get("name")
    role = data.get("role")

    if not name or not role:
        return jsonify({"error": "Both name and role are required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (name, role) VALUES (?, ?)",
        (name, role),
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return jsonify({"id": new_id, "name": name, "role": role}), 201
