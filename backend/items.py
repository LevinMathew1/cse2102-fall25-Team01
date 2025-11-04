"""Endpoints for managing marketplace items using SQLite database."""

import sqlite3
from flask import Blueprint, jsonify, request

items_bp = Blueprint("items", __name__)
DB_PATH = "backend/database.db"  # path to your SQLite file


# Helper function to connect to database
def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  
    return conn


@items_bp.route("/", methods=["GET"])
def get_all_items():
    """
    Get all items (with optional filters)
    ---
    tags:
      - Items
    parameters:
      - name: category
        in: query
        type: string
        required: false
        description: Filter by category (e.g. furniture, clothing)
      - name: style
        in: query
        type: string
        required: false
        description: Filter by style (e.g. modern, vintage)
      - name: location
        in: query
        type: string
        required: false
        description: Filter by location
    responses:
      200:
        description: Returns a filtered list of items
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

    items = [dict(row) for row in rows]
    return jsonify(items), 200


@items_bp.route("/<int:item_id>", methods=["GET"])
def get_item(item_id):
    """
    Get item by ID
    ---
    tags:
      - Items
    parameters:
      - name: item_id
        in: path
        type: integer
        required: true
        description: The ID of the item to retrieve
    responses:
      200:
        description: Item data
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
    Add a new item
    ---
    tags:
      - Items
    parameters:
      - name: body
        in: body
        required: true
        schema:
          id: Item
          required:
            - name
            - price
          properties:
            name:
              type: string
              example: "Desk Lamp"
            price:
              type: number
              example: 30
            category:
              type: string
              example: "home decor"
            style:
              type: string
              example: "minimalist"
            location:
              type: string
              example: "Hartford, CT"
            description:
              type: string
              example: "Energy-saving lamp in great condition"
            image_url:
              type: string
              example: "https://example.com/images/lamp.jpg"
    responses:
      201:
        description: Item created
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
