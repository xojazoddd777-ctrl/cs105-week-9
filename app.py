from flask import Flask, render_template

app = Flask(__name__)

GITHUB_URL = "https://github.com/xojazoddd777-ctrl"

# Add your repositories here, for example:
# {"name": "repo-name", "description": "One line about it.", "url": GITHUB_URL + "/repo-name"},
PROJECTS = []


@app.context_processor
def site():
    return {"github_url": GITHUB_URL}


@app.route("/")
def home():
    return render_template("home.html", page="home")


@app.route("/projects")
def projects():
    return render_template("projects.html", page="projects", projects=PROJECTS)


@app.route("/about")
def about():
    return render_template("about.html", page="about")


@app.route("/contact")
def contact():
    return render_template("contact.html", page="contact")


@app.errorhandler(404)
def not_found(_):
    return render_template("404.html", page=""), 404


if __name__ == "__main__":
    app.run(debug=True)
