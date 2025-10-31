from flask import Flask, jsonify, request
from models import init_db, db, Department, Incident
import os

app = Flask(__name__)
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/rnpdb")
app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

init_db(app)

@app.route("/")
def home():
    return "<h1>RNP Data Info System — Prototype</h1><p>Public landing page</p>"

@app.route("/api/departments", methods=["GET","POST"])
def departments():
    if request.method == "POST":
        data = request.json
        d = Department(name=data.get("name"))
        db.session.add(d)
        db.session.commit()
        return jsonify({"id": d.id, "name": d.name}), 201
    else:
        deps = Department.query.all()
        return jsonify([{"id":d.id,"name":d.name} for d in deps])

@app.route("/api/incidents", methods=["GET","POST"])
def incidents():
    if request.method == "POST":
        data = request.json
        inc = Incident(title=data.get("title"), description=data.get("description"))
        db.session.add(inc)
        db.session.commit()
        return jsonify({"id": inc.id}), 201
    else:
        incs = Incident.query.limit(100).all()
        return jsonify([{"id":i.id,"title":i.title} for i in incs])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)

