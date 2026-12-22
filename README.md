# Food Bank Management System

A full-stack **Food Bank Management System** built with **Python**, **Flask**, **Flask-SQLAlchemy**, **SQLite**, and **Bootstrap 5**. It allows users to manage food inventory, record incoming donations with automatic stock updates, and submit or fulfill distribution requests from recipients and shelters.

---

## Features

- **Inventory Dashboard (`/`)**
  - Summary cards showing total inventory items, total donations, and pending requests.
  - Add new food items with name, category, quantity, unit, and optional expiry date.
  - View current stock sorted by expiry date.
- **Donors & Donations (`/donors`)**
  - Record incoming donations linked to existing inventory items.
  - Automatically increments item stock levels in real time.
  - View complete donation history with timestamps.
- **Distribution Requests (`/requests`)**
  - Submit food requests for recipients or shelters.
  - Fulfill pending requests with stock validation to prevent over-allocation.
  - Automatically deducts fulfilled quantities from inventory and updates request status.
- **Desktop Packaging (Optional)**
  - Can be wrapped in a native Windows desktop window using `pywebview` and bundled into a standalone `.exe` with `PyInstaller`.

---

## Tech Stack

- **Backend:** Python 3, Flask, Flask-SQLAlchemy
- **Database:** SQLite (`foodbank.db`)
- **Frontend:** HTML5, Bootstrap 5, Jinja2 Templates
- **Desktop Build (Optional):** `pywebview`, `PyInstaller`

---

## Project Structure

```text
food-bank-app/
├── app.py                  # Main Flask application and routes
├── models.py               # SQLAlchemy database models
├── requirements.txt        # Python dependencies
├── desktop.py              # Optional pywebview desktop launcher
├── README.md               # Project documentation
├── .gitignore              # Git ignore rules
└── templates/
    ├── base.html           # Shared layout, navbar, and flash alerts
    ├── index.html          # Dashboard & inventory management
    ├── donors.html         # Donor & donation logging
    └── requests.html       # Recipient requests & fulfillment
```

---

## Database Schema

- **`FoodItem`**: `id`, `name`, `category`, `quantity`, `unit`, `expiry_date`
- **`Donation`**: `id`, `donor_name`, `contact`, `item_id` (FK), `quantity`, `donated_at`
- **`FoodRequest`**: `id`, `recipient_name`, `item_id` (FK), `quantity`, `status`, `requested_at`

---

## Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

### 2. Create and Activate a Virtual Environment

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
python -m pip install -r requirements.txt
```

### 4. Run the Application
```bash
python app.py
```

Open your browser and go to **`http://127.0.0.1:5000`**. The SQLite database (`instance/foodbank.db`) is created automatically on the first run.

---

## Building as a Windows Desktop App (`.exe`)

If you have `desktop.py` configured with `pywebview`:

```cmd
python -m pip install pywebview pyinstaller
pyinstaller --onefile --noconsole --add-data "templates;templates" --name "FoodBankDesktop" desktop.py
```

The standalone executable will be generated inside the `dist/` folder.

---

## License

This project is open-source and available for educational and personal use.