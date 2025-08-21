from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "secret123"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tickets.db'
db = SQLAlchemy(app)

# Ticket Model
class Ticket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    tickets = db.Column(db.Integer)

# Homepage
@app.route('/')
def index():
    return render_template('index.html')

# Booking Page
@app.route('/book', methods=['GET', 'POST'])
def book():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        tickets = request.form['tickets']

        booking = Ticket(name=name, email=email, tickets=tickets)
        db.session.add(booking)
        db.session.commit()

        flash("Booking successful!", "success")
        return redirect(url_for('success'))

    return render_template('booking.html')

# Success Page
@app.route('/success')
def success():
    return render_template('success.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
