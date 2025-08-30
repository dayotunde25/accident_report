from threading import Thread
from flask import current_app
from flask_mail import Message
from app import mail

def send_async_email(app, msg):
    """
    Sends an email in a background thread.
    This requires the application context to be available.
    """
    with app.app_context():
        try:
            mail.send(msg)
        except Exception as e:
            app.logger.error(f"Failed to send email: {e}", exc_info=True)

def send_email(subject, recipients, text_body, html_body, sender=None):
    """
    Main function to send an email. It composes the message and
    dispatches the background thread.
    """
    app = current_app._get_current_object()
    if sender is None:
        # Use a configured default sender
        sender = app.config.get('MAIL_DEFAULT_SENDER')

    msg = Message(subject, sender=sender, recipients=recipients)
    msg.body = text_body
    msg.html = html_body

    # Start a new thread to send the email without blocking the request
    Thread(target=send_async_email, args=(app, msg)).start()
