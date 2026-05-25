# 📒 Stationery Inventory Management System

A web-based inventory management system for stationery products, built with **Python (Flask)** and **HTML/JavaScript**. Manage stock levels, record sales, and export reports — all from your browser.

---

## 📋 Features

- 📦 View all stationery items in a clean, sortable table
- ➕ Add new items with name, quantity, and unit price
- ✏️ Edit existing items — changes recalculate total value automatically
- 🛒 Record sales and deduct sold units from stock
- ⚠️ Low stock warning for items below 50 units
- 📊 Live summary cards — total products, units, inventory value, and average price
- 💾 Export full inventory to a `.csv` file

---

## 🗂️ Project Structure

```
stationery-inventory/
├── stationery.py   # Core business logic (StationeryItem class, calculate_total_price)
├── app.py          # Flask web server and REST API
├── index.html      # Web frontend (runs in the browser)
└── README.md       # Project documentation
```

### File Descriptions

| File | Purpose |
|------|---------|
| `stationery.py` | Defines the `StationeryItem` class and `calculate_total_price()` function. All inventory logic lives here. |
| `app.py` | Flask server that exposes a REST API for the frontend. Imports and uses `stationery.py` directly. |
| `index.html` | Single-page web interface. Communicates with `app.py` via API calls. |

---

## 🚀 How to Run

### Requirements
- Python 3.0+
- Flask

### Step 1 — Install Flask
Open Command Prompt and run:
```bash
pip install flask
```
> Only needs to be done once.

### Step 2 — Navigate to the project folder
```bash
cd path\to\stationery-inventory
```
Replace `path\to\stationery-inventory` with the actual path to your folder.

### Step 3 — Start the server
```bash
python app.py
```
You should see:
```
============================================================
  Stationery Inventory Management System
  Open in Chrome: http://localhost:5000
============================================================
```

### Step 4 — Open in Chrome
```
http://localhost:5000
```

> **Keep Command Prompt open** while using the app. Closing it stops the server.  
> To stop the server, press **Ctrl + C** in Command Prompt.

---

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/inventory` | Get all inventory items |
| `POST` | `/api/inventory` | Add a new item |
| `PUT` | `/api/inventory/<name>` | Edit an existing item |
| `POST` | `/api/inventory/<name>/sell` | Record a sale (deduct stock) |
| `DELETE` | `/api/inventory/<name>` | Remove an item |
| `GET` | `/api/export` | Download inventory as CSV |

---

## 💡 How It Works

```
Browser (index.html)
       ↕  HTTP requests
Flask Server (app.py)
       ↕  imports
Business Logic (stationery.py)
```

The `StationeryItem` class in `stationery.py` handles all calculations. When the browser adds, edits, or sells an item, the Flask server calls the same Python class — meaning the web version behaves exactly like the original terminal program.

---

## 📦 Default Inventory

The system comes pre-loaded with five sample items:

| Name | Quantity | Unit Price |
|------|----------|------------|
| Pen | 200 | $1.20 |
| Pencil | 250 | $0.80 |
| Eraser | 150 | $0.50 |
| Glue stick | 100 | $1.10 |
| Writing book | 300 | $1.50 |

> Note: Inventory data is stored in memory and resets when the server restarts. To persist data across sessions, a database would need to be added.

---

## 🛠️ Built With

- [Python 3](https://www.python.org/) — backend language
- [Flask](https://flask.palletsprojects.com/) — web server framework
- [HTML / CSS / JavaScript](https://developer.mozilla.org/en-US/) — frontend
- [Tabler Icons](https://tabler.io/icons) — icon set