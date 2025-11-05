# pylint: disable=R0801
"""Endpoints for managing marketplace items using SQLite database."""

import sqlite3
from flask import Blueprint, jsonify, request

items_bp = Blueprint("items", __name__)
DB_PATH = "backend/database.db"


def get_db_connection():
    """Establish a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@items_bp.route("/", methods=["GET"])
def get_all_items():
    """
    Retrieve all items with optional filters for category, style, or location.
    ---
    tags:
      - Items
    parameters:
      - name: category
        in: query
        type: string
        required: false
        description: Filter by category (e.g., furniture)
      - name: style
        in: query
        type: string
        required: false
        description: Filter by style (e.g., modern)
      - name: location
        in: query
        type: string
        required: false
        description: Filter by location substring
    responses:
      200:
        description: Successfully retrieved filtered items
    """
    category = request.args.get("category")
    style = request.args.get("style")
    location = request.args.get("location")

    query = "SELECT * FROM items WHERE 1=1"
    params = []

    if category:
        query += " AND LOWER(category)=LOWER(?)"
        params.append(category)
    if style:
        query += " AND LOWER(style)=LOWER(?)"
        params.append(style)
    if location:
        query += " AND LOWER(location) LIKE LOWER(?)"
        params.append(f"%{location}%")

    conn = get_db_connection()
    rows = conn.execute(query, params).fetchall()
    conn.close()

    return jsonify([dict(row) for row in rows]), 200


@items_bp.route("/<int:item_id>", methods=["GET"])
def get_item(item_id):
    """
    Retrieve a specific item by its ID.
    ---
    tags:
      - Items
    parameters:
      - name: item_id
        in: path
        type: integer
        required: true
        description: ID of the item to retrieve
    responses:
      200:
        description: Item retrieved successfully
      404:
        description: Item not found
    """
    conn = get_db_connection()
    row = conn.execute("SELECT * FROM items WHERE id = ?", (item_id,)).fetchone()
    conn.close()

    if row is None:
        return jsonify({"error": "Item not found"}), 404

    return jsonify(dict(row)), 200


@items_bp.route("/", methods=["POST"])
def add_item():
    """
    Insert a new item record into the database.
    ---
    tags:
      - Items
    requestBody:
      description: Item object that needs to be added
      required: true
      content:
        application/json:
          schema:
            type: object
            properties:
              name:
                type: string
              price:
                type: number
              category:
                type: string
              style:
                type: string
              location:
                type: string
              description:
                type: string
              image_url:
                type: string
    responses:
      201:
        description: Item successfully added
    """
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO items (name, price, category, style, location, description, image_url)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            data.get("name"),
            data.get("price"),
            data.get("category"),
            data.get("style"),
            data.get("location"),
            data.get("description"),
            data.get("image_url"),
        ),
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return jsonify({"id": new_id, **data}), 201
