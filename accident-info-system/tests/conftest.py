import pytest
from app import create_app, db
from config import TestConfig
from app.models.user import User

@pytest.fixture(scope='module')
def test_app():
    """Create and configure a new app instance for each test module."""
    app = create_app(TestConfig)

    with app.app_context():
        db.create_all()
        yield app # testing happens here
        db.session.remove()
        db.drop_all()

@pytest.fixture(scope='module')
def test_client(test_app):
    """A test client for the app."""
    return test_app.test_client()

@pytest.fixture(scope='module')
def new_user(test_app):
    """Fixture for creating a new user and adding them to the database."""
    with test_app.app_context():
        user = User(name='testreporter', email='reporter@test.com', role='citizen')
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()
        yield user
        db.session.delete(user)
        db.session.commit()

@pytest.fixture(scope='function')
def logged_in_client(test_client, new_user):
    """Fixture for a client that is logged in as new_user."""
    test_client.post('/auth/login', data={
        'email': new_user.email,
        'password': 'password123'
    }, follow_redirects=True)

    yield test_client

    test_client.get('/auth/logout', follow_redirects=True)

@pytest.fixture(scope='module')
def police_user(test_app):
    """Fixture for creating a police user."""
    with test_app.app_context():
        user = User(name='testpolice', email='police@test.com', role='police')
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()
        yield user
        db.session.delete(user)
        db.session.commit()

from app.models.accident import Accident

@pytest.fixture(scope='function')
def logged_in_police_client(test_client, police_user):
    """Fixture for a client logged in as a police user."""
    test_client.post('/auth/login', data={
        'email': police_user.email,
        'password': 'password123'
    }, follow_redirects=True)

    yield test_client

    test_client.get('/auth/logout', follow_redirects=True)

@pytest.fixture(scope='module')
def test_accident(test_app, new_user):
    """Fixture for creating a test accident linked to the new_user."""
    with test_app.app_context():
        accident = Accident(
            reporter_id=new_user.id,
            location='123 Test St',
            description='A test accident from a fixture.',
            cause='testing_fixture',
            severity='minor'
        )
        db.session.add(accident)
        db.session.commit()
        yield accident

@pytest.fixture(scope='module')
def admin_user(test_app):
    """Fixture for creating an admin user."""
    with test_app.app_context():
        user = User(name='testadmin', email='admin@test.com', role='admin')
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()
        yield user
        db.session.delete(user)
        db.session.commit()

@pytest.fixture(scope='function')
def logged_in_admin_client(test_client, admin_user):
    """Fixture for a client logged in as an admin user."""
    test_client.post('/auth/login', data={
        'email': admin_user.email,
        'password': 'password123'
    }, follow_redirects=True)

    yield test_client

    test_client.get('/auth/logout', follow_redirects=True)
