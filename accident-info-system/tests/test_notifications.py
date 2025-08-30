import pytest
from unittest.mock import patch
from flask import url_for
from app.models.user import User
from app import db

@patch('app.routes.reports.send_sms')
@patch('app.routes.reports.send_email')
def test_notifications_are_sent_on_new_report(mock_send_email, mock_send_sms, logged_in_client, test_app):
    """
    GIVEN a logged-in user and existing police/hospital users
    WHEN a new accident report is submitted
    THEN check that email and SMS notification functions are called for each recipient
    """
    # 1. Create a police and hospital user to receive notifications
    with test_app.app_context():
        police_user = User(name='notify_police', email='notify_police@test.com', phone='1111111111', role='police')
        police_user.set_password('password')
        hospital_user = User(name='notify_hospital', email='notify_hospital@test.com', phone='2222222222', role='hospital')
        hospital_user.set_password('password')
        db.session.add_all([police_user, hospital_user])
        db.session.commit()

    # 2. Submit a new accident report
    response = logged_in_client.post(url_for('reports.new_report'), data={
        'location': 'Notification Test Location',
        'description': 'A test for notifications.',
        'cause': 'other',
        'severity': 'fatal',
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'Authorities have been notified' in response.data

    # 3. Assert that the notification functions were called
    assert mock_send_email.call_count == 2
    assert mock_send_sms.call_count == 2

    # 4. Check the arguments of the calls to be specific
    # Email assertions
    email_call_args = [call.kwargs for call in mock_send_email.call_args_list]
    email_recipients = [args['recipients'][0] for args in email_call_args]
    assert 'notify_police@test.com' in email_recipients
    assert 'notify_hospital@test.com' in email_recipients
    for args in email_call_args:
        assert 'New Accident Report' in args['subject']
        assert 'Notification Test Location' in args['html_body']

    # SMS assertions
    sms_call_args = [call.kwargs for call in mock_send_sms.call_args_list]
    sms_recipients = [args['to'] for args in sms_call_args]
    assert '1111111111' in sms_recipients
    assert '2222222222' in sms_recipients
    for args in sms_call_args:
        assert 'Notification Test Location' in args['message']
