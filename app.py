import os
import sys
import threading
import webbrowser
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, FoodItem, Donation, FoodRequest

if getattr(sys, "frozen", False):
    base_dir = sys._MEIPASS
    db_dir = os.path.dirname(sys.executable)
else:
    base_dir = os.path.abspath(os.path.dirname(__file__))
    db_dir = base_dir

app = Flask(__name__, template_folder=os.path.join(base_dir, "templates"))
app.config["SECRET_KEY"] = "change-this-in-production"
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{os.path.join(db_dir, 'foodbank.db')}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/")
def index():
    items = FoodItem.query.order_by(FoodItem.expiry_date.asc()).all()
    total_items = len(items)
    pending_requests = FoodRequest.query.filter_by(status="Pending").count()
    total_donations = Donation.query.count()
    return render_template(
        "index.html",
        items=items,
        total_items=total_items,
        pending_requests=pending_requests,
        total_donations=total_donations,
    )

@app.route("/add-item", methods=["POST"])
def add_item():
    expiry_str = request.form.get("expiry_date")
    expiry = datetime.strptime(expiry_str, "%Y-%m-%d").date() if expiry_str else None
    item = FoodItem(
        name=request.form["name"].strip(),
        category=request.form["category"].strip(),
        quantity=float(request.form["quantity"]),
        unit=request.form["unit"].strip(),
        expiry_date=expiry,
    )
    db.session.add(item)
    db.session.commit()
    flash("Inventory item added.", "success")
    return redirect(url_for("index"))

@app.route("/donors", methods=["GET", "POST"])
def donors():
    if request.method == "POST":
        item_id = int(request.form["item_id"])
        qty = float(request.form["quantity"])
        item = db.session.get(FoodItem, item_id)
        if item and qty > 0:
            donation = Donation(
                donor_name=request.form["donor_name"].strip(),
                contact=request.form.get("contact", "").strip(),
                item_id=item.id,
                quantity=qty,
            )
            item.quantity += qty
            db.session.add(donation)
            db.session.commit()
            flash(f"Recorded donation of {qty} {item.unit} of {item.name}.", "success")
        return redirect(url_for("donors"))

    donations = Donation.query.order_by(Donation.donated_at.desc()).all()
    items = FoodItem.query.all()
    return render_template("donors.html", donations=donations, items=items)

@app.route("/requests", methods=["GET", "POST"])
def requests_page():
    if request.method == "POST":
        item_id = int(request.form["item_id"])
        qty = float(request.form["quantity"])
        req = FoodRequest(
            recipient_name=request.form["recipient_name"].strip(),
            item_id=item_id,
            quantity=qty,
        )
        db.session.add(req)
        db.session.commit()
        flash("Food request submitted.", "info")
        return redirect(url_for("requests_page"))

    food_requests = FoodRequest.query.order_by(FoodRequest.requested_at.desc()).all()
    items = FoodItem.query.all()
    return render_template("requests.html", requests=food_requests, items=items)

@app.route("/requests/<int:req_id>/fulfill", methods=["POST"])
def fulfill_request(req_id):
    req = db.session.get(FoodRequest, req_id)
    if req and req.status == "Pending":
        if req.item.quantity >= req.quantity:
            req.item.quantity -= req.quantity
            req.status = "Fulfilled"
            db.session.commit()
            flash(f"Request #{req.id} fulfilled.", "success")
        else:
            flash(f"Insufficient stock for {req.item.name}.", "danger")
    return redirect(url_for("requests_page"))

def open_browser():
    webbrowser.open("http://127.0.0.1:5000")

if __name__ == "__main__":
    # Open the browser 1 second after starting the server
    threading.Timer(1.0, open_browser).start()
    app.run(debug=False, use_reloader=False)