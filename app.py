from flask import Flask, render_template
from content import CLINIC

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", clinic=CLINIC)

@app.route("/doctor")
def doctor():
    return render_template("doctor.html", clinic=CLINIC)

@app.route("/vaccination")
def vaccination():
    return render_template("vaccination.html", clinic=CLINIC)

@app.route("/care")
def care():
    return render_template("care.html", clinic=CLINIC)

@app.route("/faq")
def faq():
    return render_template("faq.html", clinic=CLINIC)

@app.route("/contact")
def contact():
    return render_template("contact.html", clinic=CLINIC)

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html", clinic=CLINIC), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
