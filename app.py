
from flask import Flask, render_template, request, session, redirect
from content import CLINIC

app = Flask(__name__)
app.secret_key = "praveen-child-care-secret-key"

@app.before_request
def choose_language():
    lang = request.args.get("lang")
    if lang in ("en", "hi"):
        session["lang"] = lang

@app.context_processor
def inject_globals():
    return {
        "lang": session.get("lang", "hi"),
        "clinic": CLINIC,
        "nav": [
            ("home", "/", "होम", "Home"),
            ("doctor", "/doctor", "डॉक्टर", "Doctor"),
            ("vaccination", "/vaccination", "टीकाकरण", "Vaccination"),
            ("care", "/care", "बच्चों की देखभाल", "Child Care"),
            ("faq", "/faq", "सवाल-जवाब", "FAQs"),
            ("contact", "/contact", "संपर्क", "Contact"),
        ]
    }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/doctor")
def doctor():
    return render_template("doctor.html")

@app.route("/vaccination")
def vaccination():
    return render_template("vaccination.html")

@app.route("/care")
def care():
    return render_template("care.html")

@app.route("/faq")
def faq():
    return render_template("faq.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/language/<lang>")
def language(lang):
    if lang in ("hi", "en"):
        session["lang"] = lang

    next_url = request.args.get("next", "/")
    if not next_url.startswith("/") or next_url.startswith("//"):
        next_url = "/"

    return redirect(next_url)

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
