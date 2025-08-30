from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_mail import Mail
from config import Config
import os

# Initialize extensions
db = SQLAlchemy()
login_manager = LoginManager()
mail = Mail()

# Configure login manager
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'info'


def create_app(config_class=Config):
    """
    Creates and configures the Flask application.
    This is the application factory.
    """
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Make sure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # Initialize Flask extensions
    db.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)

    # Register blueprints
    from app.routes.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    from app.routes.reports import bp as reports_bp
    app.register_blueprint(reports_bp, url_prefix='/report')

    from app.routes.dashboard import bp as dashboard_bp
    app.register_blueprint(dashboard_bp, url_prefix='/dashboard')

    from app.routes.management import bp as management_bp
    app.register_blueprint(management_bp, url_prefix='/manage')

    # A simple root route for testing
    @app.route('/')
    def index():
        return render_template('index.html', title='Home')

    # The models need to be imported before create_all() is called
    # and after db is initialized.
    with app.app_context():
        from app.models import user, accident, victim, notification
        db.create_all()

    return app
