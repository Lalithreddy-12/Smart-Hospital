from flask import Blueprint, jsonify, request
from models import Hospital, Bed
from app import db

api_bp = Blueprint("api", __name__)

@api_bp.route("/hospitals")
def api_hospitals():
    data = []
    hospitals = Hospital.query.all()
    for h in hospitals:
        available_beds = sum(1 for b in h.beds if not b.is_occupied)
        data.append({
            "id": h.id,
            "name": h.name,
            "city": h.city,
            "address": h.address,
            "available_beds": available_beds
        })
    return jsonify(data)

@api_bp.route("/bed_update", methods=["POST"])
def api_bed_update():
    body = request.get_json()
    bed = Bed.query.get(body.get("bed_id"))
    if not bed:
        return jsonify({"error": "Bed not found"}), 404
    bed.is_occupied = bool(body.get("is_occupied"))
    db.session.commit()
    return jsonify({"status": "ok"})
