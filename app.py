from flask import Flask, render_template, flash, request, redirect, url_for
# import regex as re

app = Flask(__name__)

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
        name = request.form.get("name").stripe()
        phone = request.form.get("phone").strip()
        email = request.form.get("email").strip()
        message = request.form.get("message").strip()
        if not name or not phone or not email or not message:
            flash("Please fill out all fields")
            return redirect(url_for('contact_form')) 



    return render_template('contact-form.html')

@app.route("/contact-entry")
def contact_entry():
    return render_template("contact-entry.html")

if __name__ == "__main__":
 app.run(port=5151, debug=True)