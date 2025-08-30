import os
from flask import current_app, url_for
from app.models.accident import Accident
from io import BytesIO

def test_new_report_requires_login(test_client):
    """
    GIVEN a Flask application
    WHEN the '/report/new' page is requested (GET) by an anonymous user
    THEN check that the user is redirected to the login page
    """
    response = test_client.get(url_for('reports.new_report'), follow_redirects=True)
    assert response.status_code == 200
    assert b'Sign In' in response.data
    assert b'Please log in to access this page.' in response.data

def test_successful_report_submission_no_file(logged_in_client, new_user):
    """
    GIVEN a logged-in user
    WHEN a new report is submitted (POST) without a file
    THEN check that the accident is created and the flashed message is shown
    """
    response = logged_in_client.post(url_for('reports.new_report'), data={
        'location': 'Test Street 123',
        'description': 'A test accident.',
        'cause': 'other',  # Corrected to a valid choice
        'severity': 'minor',
        'latitude': 1.0,
        'longitude': 1.0
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'Your accident report has been submitted successfully.' in response.data

    accident = Accident.query.filter_by(location='Test Street 123').first()
    assert accident is not None
    assert accident.reporter_id == new_user.id

def test_successful_report_submission_with_file(logged_in_client, new_user):
    """
    GIVEN a logged-in user
    WHEN a new report is submitted (POST) with a file
    THEN check that the accident is created and the file is saved
    """
    file_content = b'this is a test file'
    data = {
        'location': 'File Upload Test St',
        'description': 'An accident with a file.',
        'cause': 'overspeeding',  # Corrected to a valid choice
        'severity': 'serious',
        'media': (BytesIO(file_content), 'test.jpg')
    }
    response = logged_in_client.post(url_for('reports.new_report'), data=data, content_type='multipart/form-data', follow_redirects=True)

    assert response.status_code == 200
    assert b'Your accident report has been submitted successfully.' in response.data

    accident = Accident.query.filter_by(location='File Upload Test St').first()
    assert accident is not None
    assert accident.media_path == 'test.jpg'

    saved_file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], 'test.jpg')
    assert os.path.exists(saved_file_path)

    os.remove(saved_file_path)
