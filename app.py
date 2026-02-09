from flask import Flask, render_template, request, redirect, url_for
from models import db, Job, Experience, Notification

from models import db, Job
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///upskill.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Create database if it doesn't exist
if not os.path.exists('JobTracker.db'):
    with app.app_context():
        db.create_all()

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/dashboard")
def dashboard():
    jobs = Job.query.all()
    total = len(jobs)
    applied = len([j for j in jobs if j.status == "Applied"])
    interview = len([j for j in jobs if j.status == "Interview"])
    rejected = len([j for j in jobs if j.status == "Rejected"])
    not_applied = len([j for j in jobs if j.status == "Not Applied"])
    return render_template("dashboard.html", total=total, applied=applied,
                           interview=interview, rejected=rejected, not_applied=not_applied)

@app.route("/tasks", methods=["GET", "POST"])
def tasks():
    if request.method == "POST":
        name = request.form.get("name")
        status = request.form.get("status")
        if name and status:
            new_job = Job(name=name, status=status)
            db.session.add(new_job)
            db.session.commit()
            return redirect(url_for("tasks"))
    jobs = Job.query.all()
    return render_template("tasks.html", jobs=jobs)

# ---- Experience ----
@app.route("/experience", methods=["GET", "POST"])
def experience():
    if request.method == "POST":
        role = request.form.get("role")
        company = request.form.get("company")
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")
        description = request.form.get("description")
        if role and company:
            new_exp = Experience(role=role, company=company, start_date=start_date,
                                 end_date=end_date, description=description)
            db.session.add(new_exp)
            db.session.commit()
            return redirect(url_for("experience"))
    experiences = Experience.query.all()
    return render_template("experience.html", experiences=experiences)

# ---- Notifications ----
@app.route("/notifications")
def notifications():
    notes = Notification.query.all()
    return render_template("notifications.html", notifications=notes)

# ---- Logout ----
@app.route("/logout")
def logout():
    # Since no login system yet, just redirect to home
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)