from app.models.user import User

def test_register_page(test_client):
    """
    GIVEN a Flask application configured for testing
    WHEN the '/auth/register' page is requested (GET)
    THEN check that the response is valid
    """
    response = test_client.get('/auth/register')
    assert response.status_code == 200
    assert b'Register' in response.data
    assert b'Sign In' not in response.data

def test_login_page(test_client):
    """
    GIVEN a Flask application configured for testing
    WHEN the '/auth/login' page is requested (GET)
    THEN check that the response is valid
    """
    response = test_client.get('/auth/login')
    assert response.status_code == 200
    assert b'Sign In' in response.data
    assert b'Register' in response.data

def test_successful_registration(test_client):
    """
    GIVEN a Flask application
    WHEN the '/auth/register' page is posted to (POST) with valid data
    THEN check that the user is created and they are redirected to the login page
    """
    response = test_client.post('/auth/register', data={
        'name': 'testuser',
        'email': 'test@example.com',
        'password': 'password',
        'password2': 'password',
        'role': 'citizen'
    }, follow_redirects=True)
    assert response.status_code == 200
    # Check that we are redirected to the login page
    assert b'Sign In' in response.data
    assert b'Congratulations, you are now a registered user!' in response.data

    user = User.query.filter_by(email='test@example.com').first()
    assert user is not None
    assert user.name == 'testuser'
    assert user.check_password('password')

def test_login_and_logout(test_client):
    """
    GIVEN a Flask application and a registered user
    WHEN the user logs in and then logs out
    THEN check that the session is managed correctly
    """
    # Register a user to test login
    test_client.post('/auth/register', data={
        'name': 'loginuser',
        'email': 'login@example.com',
        'password': 'password',
        'password2': 'password',
        'role': 'citizen'
    })

    # Login
    response = test_client.post('/auth/login', data={
        'email': 'login@example.com',
        'password': 'password'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'You have been logged in successfully.' in response.data
    assert b'Logout' in response.data
    assert b'Login' not in response.data

    # Logout
    response = test_client.get('/auth/logout', follow_redirects=True)
    assert response.status_code == 200
    assert b'You have been logged out.' in response.data
    assert b'Login' in response.data
    assert b'Logout' not in response.data
