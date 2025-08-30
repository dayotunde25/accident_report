from functools import wraps
from flask import abort
from flask_login import current_user

def roles_required(*roles):
    """
    Decorator that ensures the current user has at least one of the specified
    roles. If the user is not authenticated or does not have the required
    role, it aborts the request with a 403 Forbidden error.

    Usage:
    @app.route('/admin')
    @login_required
    @roles_required('admin', 'police')
    def admin_dashboard():
        return 'Admin dashboard'
    """
    def wrapper(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                # This check is technically redundant if @login_required is used,
                # but it's good practice for a robust decorator.
                abort(401)
            if current_user.role not in roles:
                abort(403)
            return f(*args, **kwargs)
        return decorated_function
    return wrapper
