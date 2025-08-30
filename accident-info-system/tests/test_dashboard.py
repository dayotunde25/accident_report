import pytest
from flask import url_for
from app import db

def test_dashboard_requires_login(test_client):
    """
    GIVEN a Flask application
    WHEN the '/dashboard/' page is requested by an anonymous user
    THEN check that the user is redirected to the login page
    """
    response = test_client.get(url_for('dashboard.index'), follow_redirects=True)
    assert response.status_code == 200
    assert b'Sign In' in response.data

def test_dashboard_requires_admin_role(logged_in_police_client):
    """
    GIVEN a logged-in user with a non-admin role (e.g., police)
    WHEN the '/dashboard/' page is requested
    THEN check that a 403 Forbidden error is returned
    """
    response = logged_in_police_client.get(url_for('dashboard.index'))
    assert response.status_code == 403

def test_dashboard_accessible_by_admin(logged_in_admin_client):
    """
    GIVEN a logged-in user with the 'admin' role
    WHEN the '/dashboard/' page is requested
    THEN check that the page is accessed successfully
    """
    response = logged_in_admin_client.get(url_for('dashboard.index'))
    assert response.status_code == 200
    assert b'Analytics Dashboard' in response.data
    assert b'Accidents by Severity' in response.data
