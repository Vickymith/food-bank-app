import os
import sys
import threading
import webview
from app import app, db

# Handle paths properly when bundled into a PyInstaller .exe
if getattr(sys, "frozen", False):
    base_dir = sys._MEIPASS
    db_dir = os.path.dirname(sys.executable)
else:
    base_dir = os.path.abspath(os.path.dirname(__file__))
    db_dir = base_dir

app.template_folder = os.path.join(base_dir, "templates")
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{os.path.join(db_dir, 'foodbank.db')}"

with app.app_context():
    db.create_all()


def start_flask():
    # daemon=True ensures the server closes automatically when the window closes
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)


if __name__ == "__main__":
    server_thread = threading.Thread(target=start_flask, daemon=True)
    server_thread.start()

    webview.create_window(
        title="Food Bank Management System",
        url="http://127.0.0.1:5000",
        width=1100,
        height=720,
        min_size=(800, 600),
    )
    webview.start()