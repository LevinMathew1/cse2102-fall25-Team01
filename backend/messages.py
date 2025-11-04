"""Endpoints for handling in-app messaging between marketplace users using SQLite."""

import sqlite3
from flask import Blueprint, jsonify, request

messages_bp = Blueprint("messages", __name__)
DB_PATH = "backend/database.db"


# Helper function to connect to the database
def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@messages_bp.route("/", methods=["GET"])
def get_all_messages():
    """
    Get all messages
    ---
    tags:
      - Messages
    responses:
      200:
        description: Returns all messages in the system
    """
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM messages").fetchall()
    conn.close()

    messages = [dict(row) for row in rows]
    return jsonify(messages), 200


@messages_bp.route("/<int:msg_id>", methods=["GET"])
def get_message(msg_id):
    """
    Get a specific message by ID
    ---
    tags:
      - Messages
    parameters:
      - name: msg_id
        in: path
        type: integer
        required: true
        description: The ID of the message to retrieve
    responses:
      200:
        description: Message found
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
    Send a new message
    ---
    tags:
      - Messages
    parameters:
      - name: body
        in: body
        required: true
        schema:
          id: Message
          required:
            - sender
            - receiver
            - content
          properties:
            sender:
              type: string
              example: "Margot Santiago"
            receiver:
              type: string
              example: "Jack Michaelson"
            content:
              type: string
              example: "Hi, is this item still available?"
    responses:
      201:
        description: Message sent successfully
    """
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO messages (sender, receiver, content)
        VALUES (?, ?, ?)
        """,
        (data.get("sender"), data.get("receiver"), data.get("content")),
    )

    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return jsonify({"id": new_id, **data}), 201
