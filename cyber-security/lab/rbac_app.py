"""Lab 9 task: a small Flask web app with login and role-based access control (RBAC).
Roles: admin, user. The role is read from the SERVER-SIDE session, never from a
request parameter, cookie value the user can edit, or a header such as X-Original-URL.
Run:  pip install flask  then  python3 rbac_app.py  and open http://127.0.0.1:5000
"""
from functools import wraps
from flask import Flask, request, session, redirect, url_for, abort
from werkzeug.security import generate_password_hash, check_password_hash
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)          # signs the session cookie
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax")

# Demo users: passwords stored only as salted hashes
USERS = {
    "alice": {"pw": generate_password_hash("Adm!n-Pass-2026"), "role": "admin"},
    "bob":   {"pw": generate_password_hash("User-Pass-2026"),  "role": "user"},
}

def login_required(f):
    @wraps(f)
    def wrapper(*a, **kw):
        if "user" not in session:
            return redirect(url_for("login"))
        return f(*a, **kw)
    return wrapper

def role_required(role):
    def deco(f):
        @wraps(f)
        def wrapper(*a, **kw):
            if session.get("role") != role:      # checked on the server for every request
                abort(403)
            return f(*a, **kw)
        return login_required(wrapper)
    return deco

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = request.form.get("username", "")
        p = request.form.get("password", "")
        rec = USERS.get(u)
        if rec and check_password_hash(rec["pw"], p):
            session.clear()
            session["user"], session["role"] = u, rec["role"]
            return redirect(url_for("home"))
        return "Invalid username or password", 401   # same message for both cases
    return ('<form method="post">User <input name="username"> '
            'Password <input type="password" name="password"> <button>Login</button></form>')

@app.route("/")
@login_required
def home():
    return f"Hello {session['user']} ({session['role']}). <a href='/admin'>Admin panel</a> <a href='/logout'>Logout</a>"

@app.route("/admin")
@role_required("admin")
def admin():
    return "Admin panel: manage users"

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=False)
