from flask import Flask, render_template, flash, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

init_db()

app.config['SECRET_KEY']="bmicalc"


@app.route('/', methods=["GET","POST"])
def index():
    bmi = None
    category= ''
    if request.method== "POST":
       weight = request.form.get("weight")
       height = request.form.get("height")
    
       if not weight or not height:
            flash("Please enter both weight and height")
            return redirect(url_for('index'))
       try:
            weight = float(weight)
            height = float(height)
       except ValueError:
            flash("Please enter valid numbers for weight and height")
            return redirect(url_for('index'))
    
       if weight <= 0 or height <= 0:
            flash("Please enter a positive number for weight and height")
            return redirect(url_for('index'))
       
       bmi = calc_bmi(weight,height)
       category = bmi_category(bmi)
       
    return render_template('index.html', bmi=bmi, category=category)


def calc_bmi(weight,height):
    return round(weight / (height/100)**2, 2)

def bmi_category(bmi):
    if bmi < 16:
        return "Severe Thinness"
    elif 16 <= bmi < 17:
        return "Moderate Thinness"
    elif 17 <= bmi < 18.5:
        return "Mild Thinness"
    elif 18.5 <= bmi < 25:
        return "Normal"
    elif 25 <= bmi < 30:
        return "Overweight"
    elif 30 <= bmi < 35:
        return "Obese Class I"
    elif 35 <= bmi < 40:
        return "Obese Class II"
    else:
        return "Obese Class III"

@app.route('/contact-form', methods=["GET","POST"])
def contact_form():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()
        if not name or not phone or not email or not message:
            flash("Please fill out all fields")
            return redirect(url_for('contact_form')) 

         # save to DB
        conn = sqlite3.connect("contacts.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO contacts (name, phone, email, message)
            VALUES (?, ?, ?, ?)
        """, (name, phone, email, message))

        conn.commit()
        conn.close()

        flash("Form submitted successfully!", "success")
        return redirect(url_for('contact_form'))


    return render_template('contact-form.html')

@app.route("/contact-entry")
def contact_entry():
    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM contacts ORDER BY id DESC")
    contacts = cursor.fetchall()

    conn.close()
    return render_template("contact-entry.html", contacts=contacts)


@app.route("/contact-entry/delete/<int:id>", methods=["POST"])
def delete_contact(id):

    if not id:
        flash("Invalid ID")
        return redirect(url_for('contact_entry'))
    
    con = sqlite3.connect("contacts.db")
    cursor = con.cursor()
    cursor.execute("DELETE FROM contacts where id=?", (id,))

    con.commit()
    con.close()

    flash("Contact deleted successfully!", "success")
    return redirect(url_for("contact_entry"))


if __name__ == "__main__":
 app.run(port=5151, debug=True)