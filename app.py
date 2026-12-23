from flask import Flask, render_template, request, session, redirect, url_for
from content import CLINIC, PAGES

app = Flask(__name__)
app.secret_key = "change-this-to-a-random-secret-before-production"

@app.before_request
def choose_language():
    lang = request.args.get("lang")
    if lang in ("en", "hi"):
        session["lang"] = lang

@app.context_processor
def inject_globals():
    lang = session.get("lang", "hi")
    return {"lang": lang, "clinic": CLINIC, "nav": [
        ("home", "/", "होम", "Home"),
        ("doctor", "/doctor", "डॉक्टर", "Doctor"),
        ("vaccination", "/vaccination", "टीकाकरण", "Vaccination"),
        ("care", "/care", "बच्चों की देखभाल", "Child Care"),
        ("faq", "/faq", "सवाल-जवाब", "FAQs"),
        ("contact", "/contact", "संपर्क", "Contact"),
    ]}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/<page>")
def page(page):
    if page not in PAGES:
        return render_template("404.html"), 404
    return render_template("page.html", page=PAGES[page], page_key=page)

@app.route("/language/<lang>")
def language(lang):
    if lang in ("hi", "en"):
        session["lang"] = lang
    next_url = request.args.get("next", "/")
    # Only allow local paths to avoid open redirects.
    if not next_url.startswith("/") or next_url.startswith("//"):
        next_url = "/"
    return redirect(next_url)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
