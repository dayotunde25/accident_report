import os
from flask import render_template, flash, redirect, url_for, current_app, Blueprint, session
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app import db
from app.forms import AccidentReportForm
from app.models.accident import Accident
from app.models.user import User
from app.models.notification import Notification
from app.utils.email import send_email
from app.utils.sms import send_sms

bp = Blueprint('reports', __name__)

@bp.route('/')
@bp.route('/index')
@login_required
def index():
    """Main page for reports, could list user's reports."""
    # This is a placeholder. We'll implement a list of reports later.
    return render_template('reports/index.html', title='My Reports')

@bp.route('/new', methods=['GET', 'POST'])
@login_required
def new_report():
    """Create a new accident report."""
    form = AccidentReportForm()
    if form.validate_on_submit():
        media_filename = None
        if form.media.data:
            filename = secure_filename(form.media.data.filename)
            media_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            form.media.data.save(media_path)
            media_filename = filename

        accident = Accident(
            reporter_id=current_user.id,
            location=form.location.data,
            description=form.description.data,
            cause=form.cause.data,
            severity=form.severity.data,
            latitude=form.latitude.data,
            longitude=form.longitude.data,
            media_path=media_filename
        )

        db.session.add(accident)
        db.session.commit() # Commit here to get an ID for the accident

        # --- Notification Logic ---
        # Find recipients
        recipients = User.query.filter(User.role.in_(['police', 'hospital'])).all()

        # Prepare email content
        email_html = render_template('emails/new_accident_alert.html', accident=accident)
        email_text = render_template('emails/new_accident_alert.txt', accident=accident)

        for user in recipients:
            # Send Email
            if user.email:
                send_email(
                    subject=f"New Accident Report: #{accident.id}",
                    recipients=[user.email],
                    text_body=email_text,
                    html_body=email_html
                )
                notification_email = Notification(accident_id=accident.id, recipient=user.email, channel='Email', status='sent')
                db.session.add(notification_email)

            # Send SMS
            if user.phone:
                sms_message = f"New accident reported at {accident.location}. Case ID: {accident.id}. Severity: {accident.severity}."
                send_sms(to=user.phone, message=sms_message)
                notification_sms = Notification(accident_id=accident.id, recipient=user.phone, channel='SMS', status='sent')
                db.session.add(notification_sms)

        db.session.commit() # Commit the notification logs
        # --- End Notification Logic ---

        flash('Your accident report has been submitted successfully. Authorities have been notified.', 'success')
        session.modified = True

        return redirect(url_for('reports.index'))

    return render_template('reports/new.html', title='Report New Accident', form=form)
