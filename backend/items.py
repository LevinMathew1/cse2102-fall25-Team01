"""Endpoints for managing marketplace items, including filters and mock data."""

from flask import Blueprint, jsonify, request

items_bp = Blueprint("items", __name__)

# Mock data with images and descriptions
mock_items = [
    {
        "id": 1,
        "name": "Wooden Table",
        "price": 75,
        "category": "furniture",
        "style": "modern",
        "location": "Hartford, CT",
        "description": "Solid oak table, lightly used, seats 4.",
        "image_url": "https://example.com/images/table.jpg"
    },
    {
        "id": 2,
        "name": "Leather Jacket",
        "price": 120,
        "category": "clothing",
        "style": "vintage",
        "location": "New Haven, CT",
        "description": "Genuine leather jacket in great condition.",
        "image_url": "https://example.com/images/jacket.jpg"
    },
    {
        "id": 3,
        "name": "Desk Lamp",
        "price": 25,
        "category": "home decor",
        "style": "minimalist",
        "location": "Storrs, CT",
        "description": "LED lamp, energy efficient, perfect for study desks.",
        "image_url": "https://example.com/images/lamp.jpg"
    }
]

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
        examples:
          application/json: [
            {"id": 1, "name": "Wooden Table", "price": 75, 
            "category": "furniture", 
            "style": "modern", "location": "Hartford, CT"}
          ]
    """
    # Get optional filters
    category = request.args.get("category")
    style = request.args.get("style")
    location = request.args.get("location")

    filtered = mock_items
    if category:
        filtered = [i for i in filtered if i["category"].lower() == category.lower()]
    if style:
        filtered = [i for i in filtered if i["style"].lower() == style.lower()]
    if location:
        filtered = [i for i in filtered if location.lower() in i["location"].lower()]

    return jsonify(filtered)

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
    item = next((i for i in mock_items if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item)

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
        description: Item created (mock)
    """
    data = request.get_json()
    new_item = {
        "id": len(mock_items) + 1,
        "name": data.get("name"),
        "price": data.get("price"),
        "category": data.get("category", "misc"),
        "style": data.get("style", "default"),
        "location": data.get("location", "N/A"),
        "description": data.get("description", ""),
        "image_url": data.get("image_url", "")
    }
    mock_items.append(new_item)
    return jsonify(new_item), 201
