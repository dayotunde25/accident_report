from flask import render_template, Blueprint
from flask_login import login_required
from sqlalchemy import func
from app import db
from app.models.accident import Accident
from app.decorators import roles_required
import json

bp = Blueprint('dashboard', __name__)

@bp.route('/')
@login_required
@roles_required('admin')
def index():
    """
    Renders the analytics dashboard with data aggregated from the database.
    """
    # Total accidents
    total_accidents = db.session.query(func.count(Accident.id)).scalar()

    # Accidents by severity
    severity_counts = db.session.query(Accident.severity, func.count(Accident.id)).group_by(Accident.severity).all()
    severity_data = {
        'labels': [item[0].title() for item in severity_counts],
        'values': [item[1] for item in severity_counts]
    }

    # Accidents by cause
    cause_counts = db.session.query(Accident.cause, func.count(Accident.id)).group_by(Accident.cause).all()
    cause_data = {
        'labels': [item[0].replace('_', ' ').title() for item in cause_counts],
        'values': [item[1] for item in cause_counts]
    }

    return render_template(
        'dashboard/index.html',
        title='Analytics Dashboard',
        total_accidents=total_accidents,
        severity_data_json=json.dumps(severity_data),
        cause_data_json=json.dumps(cause_data)
    )
