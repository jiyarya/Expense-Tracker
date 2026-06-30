from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Jiya@1798",
    database="expense_tracker"
)

cursor = db.cursor()

@app.route('/', methods=['GET', 'POST'])
def home():

    if request.method == 'POST':

        amount = request.form['amount']
        category = request.form['category']

        query = "INSERT INTO expenses (amount, category) VALUES (%s, %s)"
        values = (amount, category)

        cursor.execute(query, values)
        db.commit()

    search = request.args.get("search")

    if search:
        query = "SELECT * FROM expenses WHERE category LIKE %s"
        cursor.execute(query, ('%' + search + '%',))
    else:
        cursor.execute("SELECT * FROM expenses")

    expenses = cursor.fetchall()

    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    if total is None:
        total = 0

    return render_template(
        "home.html",
        expenses=expenses,
        total=total
    )

@app.route('/delete/<int:id>')
def delete(id):

    query = "DELETE FROM expenses WHERE id = %s"
    cursor.execute(query, (id,))
    db.commit()

    return redirect('/')

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/contact')
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)