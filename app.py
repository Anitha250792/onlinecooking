from flask import Flask, render_template,  request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
import os

# ---------------------- Config ---------------------- #
app = Flask(__name__)
app.config['SECRET_KEY'] = 'root'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# ---------------------- DB Init --------------------- #
db = SQLAlchemy(app)

# ---------------------- Models ---------------------- #
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(60), nullable=False)

    def __repr__(self):
        return f"User('{self.email}')"

# ---------------------- Routes ---------------------- #
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/baking')
def baking():
    return render_template('baking.html')

@app.route('/cloud')
def cloud():
    return render_template('cloud.html')

@app.route('/courses')
def courses():
    return render_template('courses.html')


@app.route('/better')
def better():
    return render_template('better.html')

@app.route('/support')
def support():
    return render_template('support.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        # Add authentication logic here
        flash (f"Logged in as: {email}")
        return redirect(url_for('home'))

    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        confirm = request.form['confirm']

        if password != confirm:
            flash("Passwords do not match.")
            return redirect(url_for('signup'))
        # 🔍 Check if email already exists
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash("Email already registered. Please login or use a different email.")
            return redirect(url_for('signup'))
        try:
            new_user = User(email=email, password=password)
            db.session.add(new_user)
            db.session.commit()
            flash("Account created successfully. Please login.")
            return redirect(url_for('login'))
        except Exception as e:
            db.session.rollback()
            flash("An error occurred while creating the account. Please try again.")
            print("Signup Error:", e)  # For debugging; you can remove in production

    return render_template('signup.html')


if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)
