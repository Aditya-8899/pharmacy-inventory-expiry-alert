from flask import Flask, render_template, request, redirect
from prometheus_client import Counter, generate_latest
from prometheus_client import CONTENT_TYPE_LATEST
from datetime import date, timedelta
import sqlite3

app = Flask(__name__)

REQUESTS = Counter(
    'pharmacy_requests_total',
    'Total pharmacy application requests'
)

def get_db():
    conn = sqlite3.connect('pharmacy.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS medicines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            batch TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            expiry DATE NOT NULL
        )
    """)

    conn.commit()
    conn.close()

@app.before_request
def count_requests():
    REQUESTS.inc()

@app.route('/')
def home():

    conn = get_db()

    medicines = conn.execute(
        "SELECT * FROM medicines ORDER BY expiry"
    ).fetchall()

    conn.close()

    today = date.today()
    warning = today + timedelta(days=30)

    result = []

    for medicine in medicines:

        expiry = date.fromisoformat(medicine['expiry'])

        if expiry < today:
            status = "Expired"
        elif expiry <= warning:
            status = "Expiring Soon"
        else:
            status = "Good"

        result.append({
            'id': medicine['id'],
            'name': medicine['name'],
            'batch': medicine['batch'],
            'quantity': medicine['quantity'],
            'expiry': medicine['expiry'],
            'status': status
        })

    return render_template(
        'index.html',
        medicines=result
    )

@app.route('/add', methods=['POST'])
def add():

    name = request.form['name'].strip()
    batch = request.form['batch'].strip()
    quantity = int(request.form['quantity'])
    expiry = date.fromisoformat(request.form['expiry'])

    if not name or not batch or quantity < 0:
        return "Invalid medicine details", 400

    conn = get_db()

    conn.execute("""
        INSERT INTO medicines
        (name, batch, quantity, expiry)
        VALUES (?, ?, ?, ?)
    """, (name, batch, quantity, expiry.isoformat()))

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/delete/<int:medicine_id>')
def delete(medicine_id):

    conn = get_db()

    conn.execute(
        "DELETE FROM medicines WHERE id = ?",
        (medicine_id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/metrics')
def metrics():

    return generate_latest(), 200, {
        'Content-Type': CONTENT_TYPE_LATEST
    }

init_db()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
