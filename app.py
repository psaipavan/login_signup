from flask import Flask, render_template, request, redirect, session
from pymongo import MongoClient

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Required for session

# Step 1: Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client['hivitrax']  # Database name
signup_collection = db['signup_details']  # Collection name

# Home redirects to signup
@app.route('/')
def index():
    return redirect('/signup')

# Signup Route
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        if not username or not password:
            return "Username and password are required."

        # Check for duplicates
        if signup_collection.find_one({'username': username}):
            return "Username already exists."

        # Save user to DB
        signup_collection.insert_one({'username': username, 'password': password})

        # Set session and redirect
        session['username'] = username
        return redirect('/home')

    return render_template('signup.html')

# Login Route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        # Check if user exists
        user = signup_collection.find_one({'username': username})

        if not user:
            # Redirect to signup page if user not found
            return redirect('/signup')

        if user['password'] != password:
            # Incorrect password
            return "Incorrect password."

        # Login successful
        session['username'] = username
        return redirect('/home')

    return render_template('login.html')

# Home Page Route
@app.route('/home')
def home():
    if 'username' in session:
        return render_template('home.html', username=session['username'])
    return redirect('/login')


# Logout Route (optional)
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect('/login')

# Run Flask App
if __name__ == '__main__':
    app.run(debug=True)
