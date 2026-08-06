from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "your_secret_key"

# Dummy user store example
users = {
    "user@example.com": generate_password_hash("password123")
}

@app.route('/')
def index():
    # Redirect to home if logged in, else login page
    if session.get('user'):
        return redirect(url_for('home'))
    return redirect(url_for('login'))

@app.route('/login', methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        email = request.form.get('email')
        password = request.form.get('password')
        hash_pw = users.get(email)
        if hash_pw and check_password_hash(hash_pw, password):
            session['user'] = email
            return redirect(url_for('home'))
        else:
            error = "Invalid credentials"
    return render_template('login.html', error=error)

@app.route('/home')
def home():
    if not session.get('user'):
        return redirect(url_for('login'))
    return render_template('home.html', name=session.get('user'))

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == "__main__":
    app.run(debug=True)
