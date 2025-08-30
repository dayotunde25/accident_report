import pytest
from flask import url_for

def test_accident_list_requires_login(test_client):
    """
    GIVEN a Flask application
    WHEN the '/manage/accidents' page is requested by an anonymous user
    THEN check that the user is redirected to the login page
    """
    response = test_client.get(url_for('management.accident_list'), follow_redirects=True)
    assert response.status_code == 200
    assert b'Sign In' in response.data
    assert b'Please log in to access this page.' in response.data

def test_accident_list_requires_correct_role(test_client, new_user):
    """
    GIVEN a logged-in user with the 'citizen' role
    WHEN the '/manage/accidents' page is requested
    THEN check that a 403 Forbidden error is returned
    """
    # new_user fixture from conftest has the 'citizen' role by default
    test_client.post(url_for('auth.login'), data={
        'email': new_user.email,
        'password': 'password123'
    }, follow_redirects=True)

    response = test_client.get(url_for('management.accident_list'))
    assert response.status_code == 403 # Forbidden

    test_client.get(url_for('auth.logout'))

def test_accident_list_accessible_by_police(logged_in_police_client):
    """
    GIVEN a logged-in user with the 'police' role
    WHEN the '/manage/accidents' page is requested
    THEN check that the page is accessed successfully
    """
    response = logged_in_police_client.get(url_for('management.accident_list'))
    assert response.status_code == 200
    assert b'Accident Management' in response.data

def test_accident_detail_view(logged_in_police_client, test_accident):
    """
    GIVEN a logged-in police user and an existing accident
    WHEN the detail page for the accident is requested
    THEN check that the page is displayed with the correct information
    """
    response = logged_in_police_client.get(url_for('management.accident_detail', accident_id=test_accident.id))
    assert response.status_code == 200
    assert bytes(test_accident.location, 'utf-8') in response.data
    assert b'Verify Report' in response.data

from app.models.user import User

def test_accident_status_change(logged_in_police_client, test_accident):
    """
    GIVEN a logged-in police user and an existing accident
    WHEN the status of the accident is changed via a POST request
    THEN check that the status is updated in the database and a success message is flashed
    """
    # 1. Verify the report
    response_verify = logged_in_police_client.post(
        url_for('management.accident_detail', accident_id=test_accident.id),
        data={'action': 'verify'},
        follow_redirects=True
    )
    assert response_verify.status_code == 200
    assert b'has been verified' in response_verify.data
    assert test_accident.status == 'verified'

    # 2. Mark the report as false
    response_reject = logged_in_police_client.post(
        url_for('management.accident_detail', accident_id=test_accident.id),
        data={'action': 'reject'},
        follow_redirects=True
    )
    assert response_reject.status_code == 200
    assert b'has been marked as false' in response_reject.data
    assert test_accident.status == 'false'

def test_user_list_view(logged_in_admin_client):
    """
    GIVEN a logged-in admin user
    WHEN the user list page is requested
    THEN check that the page is displayed with a list of users
    """
    response = logged_in_admin_client.get(url_for('management.user_list'))
    assert response.status_code == 200
    assert b'User Management' in response.data
    assert b'testadmin' in response.data # The admin user themselves

def test_delete_user(logged_in_admin_client, new_user):
    """
    GIVEN a logged-in admin user and another user
    WHEN the admin deletes the other user
    THEN check that the user is removed from the database
    """
    user_to_delete_id = new_user.id
    response = logged_in_admin_client.post(
        url_for('management.delete_user', user_id=user_to_delete_id),
        follow_redirects=True
    )
    assert response.status_code == 200
    assert b'has been deleted' in response.data
    deleted_user = User.query.get(user_to_delete_id)
    assert deleted_user is None

def test_admin_cannot_delete_self(logged_in_admin_client, admin_user):
    """
    GIVEN a logged-in admin user
    WHEN the admin tries to delete themselves
    THEN check that the action is prevented
    """
    response = logged_in_admin_client.post(
        url_for('management.delete_user', user_id=admin_user.id),
        follow_redirects=True
    )
    assert response.status_code == 200
    assert b'You cannot delete your own account.' in response.data
    admin_still_exists = User.query.get(admin_user.id)
    assert admin_still_exists is not None
