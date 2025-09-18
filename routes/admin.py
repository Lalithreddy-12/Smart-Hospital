from flask import Blueprint, render_template
from models import Hospital, Bed, Token

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/")
def dashboard():
    hospitals = Hospital.query.all()
    beds = Bed.query.all()
    tokens = Token.query.order_by(Token.created_at.desc()).all()
    return render_template("admin.html", hospitals=hospitals, beds=beds, tokens=tokens)
