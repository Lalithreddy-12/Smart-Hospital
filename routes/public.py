from flask import Blueprint, render_template
from models import Hospital

public_bp = Blueprint("public", __name__)

@public_bp.route("/")
def index():
    return render_template("index.html")

@public_bp.route("/hospitals")
def hospitals():
    hospitals = Hospital.query.all()
    return render_template("hospitals.html", hospitals=hospitals)
