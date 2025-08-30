from flask import render_template, flash, redirect, url_for, Blueprint, request
from flask_login import login_required, current_user
from app import db
from app.models.accident import Accident
from app.decorators import roles_required

bp = Blueprint('management', __name__)

@bp.route('/accidents')
@login_required
@roles_required('admin', 'police')
def accident_list():
    """
    Displays a list of all accident reports for management.
    """
    accidents = Accident.query.order_by(Accident.reported_at.desc()).all()
    return render_template('management/accident_list.html', accidents=accidents, title='Accident Management')

from app.models.user import User

@bp.route('/accidents/<int:accident_id>', methods=['GET', 'POST'])
@login_required
@roles_required('admin', 'police')
def accident_detail(accident_id):
    """
    Displays the details of a single accident report and handles status changes.
    """
    accident = db.get_or_404(Accident, accident_id)
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'verify':
            accident.status = 'verified'
            flash(f'Accident report #{accident.id} has been verified.', 'success')
        elif action == 'reject':
            accident.status = 'false'
            flash(f'Accident report #{accident.id} has been marked as false.', 'warning')

        db.session.commit()
        return redirect(url_for('management.accident_list'))

    return render_template('management/accident_detail.html', accident=accident, title='Accident Detail')

@bp.route('/users')
@login_required
@roles_required('admin')
def user_list():
    """Displays a list of all users for management."""
    users = User.query.all()
    return render_template('management/user_list.html', users=users, title='User Management')

@bp.route('/users/<int:user_id>/delete', methods=['POST'])
@login_required
@roles_required('admin')
def delete_user(user_id):
    """Deletes a user."""
    user = db.get_or_404(User, user_id)
    # Prevent admin from deleting themselves
    if user.id == current_user.id:
        flash('You cannot delete your own account.', 'danger')
        return redirect(url_for('management.user_list'))

    db.session.delete(user)
    db.session.commit()
    flash(f'User {user.name} has been deleted.', 'success')
    return redirect(url_for('management.user_list'))
