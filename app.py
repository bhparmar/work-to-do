
from flask import Flask, request, jsonify, send_from_directory
import csv, os

app = Flask(__name__, static_folder='.')

CSV_FILE='activities.csv'
FIELDS=["Activity","Priority","Date","Time","Location","Category","Status"]

def init_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE,'w',newline='') as f:
            csv.DictWriter(f,fieldnames=FIELDS).writeheader()

init_csv()

@app.route("/")
def home():
    return send_from_directory(".", "dashboard_backend.html")

@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    with open(CSV_FILE,newline='') as f:
        return jsonify(list(csv.DictReader(f)))

@app.route("/api/tasks", methods=["POST"])
def add_task():
    d=request.json
    with open(CSV_FILE,"a",newline='') as f:
        w=csv.DictWriter(f,fieldnames=FIELDS)
        w.writerow(d)
    return jsonify({"ok":True})

@app.route("/api/tasks", methods=["PUT"])
def save_all():
    rows=request.json
    with open(CSV_FILE,"w",newline='') as f:
        w=csv.DictWriter(f,fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    return jsonify({"ok":True})

if __name__=="__main__":
    app.run(debug=True)
