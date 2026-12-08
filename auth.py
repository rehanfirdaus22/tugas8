# auth.py
# Decorator untuk autentikasi (login_required) dan otorisasi (role_required).

from functools import wraps

from flask import abort, flash, redirect, session, url_for

from users import USERS


def user_saat_ini():
    """Data pengguna yang sedang login (dict), atau None bila belum login."""
    username = session.get("username")
    user = USERS.get(username)
    return {"username": username, **user} if user else None


def login_required(f):
    """Pengguna yang belum login diarahkan ke halaman login."""
    @wraps(f)  # menjaga nama fungsi asli, penting untuk url_for
    def wrapper(*args, **kwargs):
        if user_saat_ini() is None:
            session.clear()  # session lama yang tidak valid dibuang
            flash("Silakan login dahulu.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return wrapper


def role_required(*roles):
    """Pengguna yang sudah login tetapi perannya tidak sesuai mendapat 403 Forbidden."""
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if session.get("role") not in roles:
                abort(403)
            return f(*args, **kwargs)
        return wrapper
    return decorator
