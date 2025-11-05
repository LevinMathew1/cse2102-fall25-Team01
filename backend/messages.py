# pylint: disable=R0801
"""Endpoints for handling in-app messaging between marketplace users using SQLite."""

import sqlite3
from flask import Blueprint, jsonify, request

messages_bp = Blueprint("messages", __name__)
DB_PATH = "backend/database.db"


def get_db_connection():
    """Establish a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@messages_bp.route("/", methods=["GET"])
def get_all_messages():
    """
    Retrieve all stored messages.
    ---
    tags:
      - Messages
    responses:
      200:
        description: Successfully retrieved all messages from the database.
    """
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM messages").fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows]), 200


@messages_bp.route("/<int:msg_id>", methods=["GET"])
def get_message(msg_id):
    """
    Retrieve a message by ID.
    ---
    tags:
      - Messages
    parameters:
      - name: msg_id
        in: path
        type: integer
        required: true
        description: ID of the message to retrieve
    responses:
      200:
        description: Message retrieved successfully
      404:
        description: Message not found
    """
    conn = get_db_connection()
    row = conn.execute("SELECT * FROM messages WHERE id = ?", (msg_id,)).fetchone()
    conn.close()

    if row is None:
        return jsonify({"error": "Message not found"}), 404

    return jsonify(dict(row)), 200


@messages_bp.route("/", methods=["POST"])
def send_message():
    """
    Insert a new message into the database.
    ---
    tags:
      - Messages
    requestBody:
      description: Message data to be added
      required: true
      content:
        application/json:
          schema:
            type: object
            properties:
              sender:
                type: string
                example: "Alice"
              receiver:
                type: string
                example: "Bob"
              content:
                type: string
                example: "Hi, is the item still available?"
    responses:
      201:
        description: Message successfully added to the database.
    """
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO messages (sender, receiver, content) VALUES (?, ?, ?)",
        (data.get("sender"), data.get("receiver"), data.get("content")),
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return jsonify({"id": new_id, **data}), 201
