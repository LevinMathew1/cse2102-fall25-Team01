# pylint: disable=R0801
"""Endpoints for managing marketplace users using SQLite database."""

import sqlite3
from flask import Blueprint, jsonify, request

users_bp = Blueprint("users", __name__)
DB_PATH = "backend/database.db"


def get_db_connection():
    """Establish a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@users_bp.route("/", methods=["GET"])
def get_all_users():
    """Retrieve all registered users."""
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM users").fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows]), 200


@users_bp.route("/<int:user_id>", methods=["GET"])
def get_user(user_id):
    """Retrieve a specific user by ID."""
    conn = get_db_connection()
    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    conn.close()

    if row is None:
        return jsonify({"error": "User not found"}), 404

    return jsonify(dict(row)), 200


@users_bp.route("/", methods=["POST"])
def create_user():
    """Insert a new user record into the database."""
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
