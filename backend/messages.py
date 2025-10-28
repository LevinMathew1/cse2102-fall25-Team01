"""Endpoints for handling mock in-app messaging between marketplace users."""

from flask import Blueprint, jsonify, request

messages_bp = Blueprint("messages", __name__)

mock_messages = [
    {
        "id": 1,
        "sender": "Margot Santiago",
        "receiver": "Jack Michaelson",
        "content": "Is the table still available?"
    },
    {
        "id": 2,
        "sender": "Jack Michaelson",
        "receiver": "Margot Santiago",
        "content": "Yes! It's still available."
    }
]


@messages_bp.route("/", methods=["GET"])
def get_all_messages():
    """
    Get all messages
    ---
    tags:
      - Messages
    responses:
      200:
        description: Returns all user messages
        examples:
          application/json: [
            {"id": 1, "sender": "Margot Santiago", 
            "receiver": "Jack Michaelson", 
            "content": "Is the table still available?"},
            {"id": 2, "sender": "Jack Michaelson", 
            "receiver": "Margot Santiago", 
            "content": "Yes! It's still available."}
          ]
    """
    return jsonify(mock_messages)

@messages_bp.route("/<int:msg_id>", methods=["GET"])
def get_message(msg_id):
    """
    Get message by ID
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
        description: Message found
        examples:
          application/json: {"id": 1, "sender": 
          "Margot Santiago", "receiver": "Jack Michaelson", 
          "content": "Is the table still available?"}
      404:
        description: Message not found
        examples:
          application/json: {"error": "Message not found"}
    """
    message = next((m for m in mock_messages if m["id"] == msg_id), None)
    if not message:
        return jsonify({"error": "Message not found"}), 404
    return jsonify(message)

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
        description: Message sent successfully (mock)
        examples:
          application/json: {"id": 3, "sender": "Margot Santiago", 
          "receiver": "Jack Michaelson", "content": 
          "Hi, is this item still available?"}
    """
    data = request.get_json()
    new_message = {
        "id": len(mock_messages) + 1,
        "sender": data.get("sender"),
        "receiver": data.get("receiver"),
        "content": data.get("content")
    }
    mock_messages.append(new_message)
    return jsonify(new_message), 201
