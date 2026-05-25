# =============================================================================
# app.py  —  Web server for the Stationery Inventory Management System
# -----------------------------------------------------------------------------
# Wraps stationery.py in a small Flask API so the browser-based frontend can
# read and modify the inventory using the same StationeryItem class and
# calculate_total_price() function defined in stationery.py.
#
# How to run:
#   1. Put app.py in the SAME folder as stationery.py
#   2. Install Flask once:   pip install flask
#   3. Start the server:     python app.py
#   4. Open in Chrome:       http://localhost:5000
# =============================================================================

from flask import Flask, jsonify, request, send_from_directory
import os

from stationery import StationeryItem, calculate_total_price   # your original module

app = Flask(__name__, static_folder=".")

# ---------------------------------------------------------------------------
# In-memory inventory — pre-loaded with the five sample items from main.py
# ---------------------------------------------------------------------------
inventory: list[StationeryItem] = [
    StationeryItem("Pen",          200, 1.20),
    StationeryItem("Pencil",       250, 0.80),
    StationeryItem("Eraser",       150, 0.50),
    StationeryItem("Glue stick",   100, 1.10),
    StationeryItem("Writing book", 300, 1.50),
]

CSV_FILENAME = "stationery_inventory.csv"


# ---------------------------------------------------------------------------
# Helper
# ---------------------------------------------------------------------------
def find_item(name: str) -> StationeryItem | None:
    """Case-insensitive lookup — mirrors the helper in main.py."""
    for item in inventory:
        if item.name.strip().lower() == name.strip().lower():
            return item
    return None

def item_to_dict(item: StationeryItem, index: int) -> dict:
    return {
        "no":          index + 1,
        "name":        item.name,
        "quantity":    item.quantity,
        "price":       round(item.price, 2),
        "total_price": round(item.total_price, 2),
    }


# ---------------------------------------------------------------------------
# Serve the frontend
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    return send_from_directory(".", "index.html")


# ---------------------------------------------------------------------------
# API — GET /api/inventory
# Returns the full inventory as JSON.
# ---------------------------------------------------------------------------
@app.route("/api/inventory", methods=["GET"])
def get_inventory():
    return jsonify([item_to_dict(i, idx) for idx, i in enumerate(inventory)])


# ---------------------------------------------------------------------------
# API — POST /api/inventory
# Body: { "name": str, "quantity": int, "price": float }
# Adds a new item using StationeryItem() from stationery.py.
# ---------------------------------------------------------------------------
@app.route("/api/inventory", methods=["POST"])
def add_item():
    data = request.get_json()
    name     = str(data.get("name", "")).strip()
    quantity = data.get("quantity")
    price    = data.get("price")

    if not name:
        return jsonify({"error": "Item name is required."}), 400
    try:
        quantity = int(quantity)
        price    = float(price)
    except (TypeError, ValueError):
        return jsonify({"error": "Quantity must be a whole number and price a decimal."}), 400
    if quantity < 0:
        return jsonify({"error": "Quantity cannot be negative."}), 400
    if price < 0:
        return jsonify({"error": "Price cannot be negative."}), 400
    if find_item(name):
        return jsonify({"error": f'"{name}" already exists in inventory.'}), 409

    # Uses StationeryItem from stationery.py — total_price calculated inside __init__
    item = StationeryItem(name, quantity, price)
    inventory.append(item)
    return jsonify(item_to_dict(item, len(inventory) - 1)), 201


# ---------------------------------------------------------------------------
# API — PUT /api/inventory/<name>
# Body: { "name"?: str, "quantity"?: int, "price"?: float }
# Edits an existing item using item.update() from stationery.py.
# ---------------------------------------------------------------------------
@app.route("/api/inventory/<path:name>", methods=["PUT"])
def edit_item(name):
    item = find_item(name)
    if item is None:
        return jsonify({"error": f'"{name}" not found in inventory.'}), 404

    data     = request.get_json()
    new_name = str(data.get("name", item.name)).strip() or None
    new_qty  = data.get("quantity")
    new_price= data.get("price")

    if new_qty is not None:
        try:
            new_qty = int(new_qty)
        except (TypeError, ValueError):
            return jsonify({"error": "Quantity must be a whole number."}), 400
        if new_qty < 0:
            return jsonify({"error": "Quantity cannot be negative."}), 400

    if new_price is not None:
        try:
            new_price = float(new_price)
        except (TypeError, ValueError):
            return jsonify({"error": "Price must be a decimal number."}), 400
        if new_price < 0:
            return jsonify({"error": "Price cannot be negative."}), 400

    # Check for duplicate name (if the name is being changed)
    if new_name and new_name.lower() != item.name.lower() and find_item(new_name):
        return jsonify({"error": f'"{new_name}" already exists in inventory.'}), 409

    # Uses item.update() from stationery.py — total_price recalculated inside
    item.update(name=new_name, quantity=new_qty, price=new_price)
    idx = inventory.index(item)
    return jsonify(item_to_dict(item, idx))


# ---------------------------------------------------------------------------
# API — POST /api/inventory/<name>/sell
# Body: { "quantity": int }
# Deducts sold stock using item.update() from stationery.py.
# ---------------------------------------------------------------------------
@app.route("/api/inventory/<path:name>/sell", methods=["POST"])
def sell_item(name):
    item = find_item(name)
    if item is None:
        return jsonify({"error": f'"{name}" not found in inventory.'}), 404

    data = request.get_json()
    try:
        sold_qty = int(data.get("quantity"))
    except (TypeError, ValueError):
        return jsonify({"error": "Quantity must be a whole number."}), 400

    if sold_qty <= 0:
        return jsonify({"error": "Sold quantity must be greater than zero."}), 400
    if sold_qty > item.quantity:
        return jsonify({"error": f"Sold quantity ({sold_qty}) exceeds current stock ({item.quantity})."}), 400

    # Uses item.update() from stationery.py — mirrors option_3_update_sold() in main.py
    item.update(quantity=item.quantity - sold_qty)
    idx = inventory.index(item)
    return jsonify(item_to_dict(item, idx))


# ---------------------------------------------------------------------------
# API — DELETE /api/inventory/<name>
# Removes an item from the inventory list.
# ---------------------------------------------------------------------------
@app.route("/api/inventory/<path:name>", methods=["DELETE"])
def delete_item(name):
    item = find_item(name)
    if item is None:
        return jsonify({"error": f'"{name}" not found in inventory.'}), 404
    inventory.remove(item)
    return jsonify({"message": f'"{item.name}" removed from inventory.'})


# ---------------------------------------------------------------------------
# API — GET /api/export
# Returns the inventory as a CSV file download — mirrors option_5_save_csv().
# ---------------------------------------------------------------------------
@app.route("/api/export", methods=["GET"])
def export_csv():
    import csv, io
    output = io.StringIO()
    fieldnames = ["NO.", "Name", "Quantity", "Price($)", "Total Price($)"]
    writer = csv.DictWriter(output, fieldnames=fieldnames)
    writer.writeheader()
    for idx, item in enumerate(inventory, start=1):
        writer.writerow({
            "NO."           : idx,
            "Name"          : item.name,
            "Quantity"      : item.quantity,
            "Price($)"      : f"{item.price:.2f}",
            "Total Price($)": f"{item.total_price:.2f}",
        })
    from flask import Response
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": f"attachment; filename={CSV_FILENAME}"}
    )


if __name__ == "__main__":
    print("=" * 60)
    print("  Stationery Inventory Management System")
    print("  Open in Chrome: http://localhost:5000")
    print("=" * 60)
    app.run(debug=True, port=5000)
