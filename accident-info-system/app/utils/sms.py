import requests
from threading import Thread
from flask import current_app

def send_async_sms(app, payload):
    """
    Sends an SMS in a background thread using the Termii API.
    """
    with app.app_context():
        url = "https://api.ng.termii.com/api/sms/send"
        headers = {'Content-Type': 'application/json'}
        try:
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()  # Raise an exception for bad status codes
            app.logger.info(f"SMS sent successfully: {response.json()}")
        except requests.exceptions.RequestException as e:
            app.logger.error(f"Failed to send SMS: {e}", exc_info=True)

def send_sms(to, message):
    """
    Main function to send an SMS. It composes the payload and
    dispatches the background thread.
    """
    app = current_app._get_current_object()
    api_key = app.config.get('TERMII_API_KEY')
    sender_id = app.config.get('TERMII_SENDER_ID')

    if not all([api_key, sender_id, to, message]):
        app.logger.warning("SMS configuration or parameters missing, skipping SMS.")
        return

    payload = {
        "to": to,
        "from": sender_id,
        "sms": message,
        "type": "plain",
        "channel": "generic",
        "api_key": api_key,
    }

    Thread(target=send_async_sms, args=(app, payload)).start()
