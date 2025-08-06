from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "your_secret_key"

users = []
comments = []

LOGIN_USER = "Farhanproxy_SPSC"
LOGIN_PASS = "godservantproxy_sps_farhan@31415"

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        school = request.form["school"]
        if name and school:
            users.append({"name": name, "school": school})
            return redirect(url_for("welcome"))
        else:
            flash("All fields are required.")
    return render_template("register.html")

@app.route("/welcome")
def welcome():
    return render_template("welcome.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form["name"]
        password = request.form["password"]
        if name == LOGIN_USER and password == LOGIN_PASS:
            return redirect(url_for("dashboard"))
        else:
            flash("Unauthorized. Please use the comment box to request access.")
            comments.append("[System] Unauthorized login attempt.")
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/comments", methods=["GET", "POST"])
def comment_box():
    if request.method == "POST":
        comment = request.form["comment"]
        if comment:
            comments.append(comment)
            flash("Comment sent to host.")
    return render_template("comment_box.html")

@app.route("/recorded")
def recorded_classes():
    sample_videos = [
        {"title": "Dec 1 Class", "url": "https://video.example.com/class1"},
        {"title": "Jan 5 Class", "url": "https://video.example.com/class2"},
    ]
    return render_template("recorded_classes.html", videos=sample_videos)

if __name__ == "__main__":
    app.run(debug=True)
