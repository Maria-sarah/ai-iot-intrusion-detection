from flask import Flask, render_template, redirect, request, url_for
from config import Config
from extensions import db, login_manager, socketio
from models import User, IntrusionLog, IntrusionCategory
from sqlalchemy.orm import joinedload
from flask_login import login_user, logout_user, current_user, login_required
from sqlalchemy import func


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
login_manager.init_app(app)
socketio.init_app(app)

#IMPORTANT — Configure Login Redirect
login_manager.login_view = "login"
login_manager.login_message = ""


# ==============================
# USER SESSION LOADER
# ==============================
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ==============================
# ROUTES
# ==============================

@app.route("/")
def index():
    return redirect(url_for("login"))

@app.route("/api/dashboard-stats")
@login_required
def dashboard_stats():

    total_intrusions = IntrusionLog.query.count()

    # Attack type wise count
    category_counts = (
        db.session.query(
            IntrusionCategory.category_name,
            func.count(IntrusionLog.id)
        )
        .join(IntrusionLog, IntrusionLog.category_id == IntrusionCategory.id)
        .group_by(IntrusionCategory.category_name)
        .all()
    )

    labels = [c[0] for c in category_counts]
    data = [c[1] for c in category_counts]

    return {
        "total_intrusions": total_intrusions,
        "attack_labels": labels,
        "attack_data": data
    }




# ------------------------------
# LOGIN
# ------------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if user:
            # For now simple password check (you can upgrade to bcrypt later)
            if user.password_hash == password:
                login_user(user)
                return redirect(url_for("dashboard"))

        return render_template("login.html", error="Invalid Credentials")

    return render_template("login.html")


# ------------------------------
# LOGOUT
# ------------------------------
@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("login"))


# ------------------------------
# DASHBOARD
# ------------------------------
@app.route("/dashboard")
@login_required
def dashboard():
    total_intrusions = IntrusionLog.query.count()
    total_categories = IntrusionCategory.query.count()
    total_users = User.query.count()

    return render_template(
        "dashboard.html",
        total_intrusions=total_intrusions,
        total_categories=total_categories,
        total_users=total_users
    )


# ------------------------------
# USERS
# ------------------------------
@app.route("/users")
@login_required
def users():
    users = User.query.all()
    return render_template("users.html", users=users)


@app.route("/users/delete/<int:id>", methods=["POST"])
@login_required
def delete_user(id):

    user = User.query.get_or_404(id)

    # Optional safety: prevent deleting yourself
    if user.id == current_user.id:
        return redirect(url_for("users"))

    db.session.delete(user)
    db.session.commit()

    return redirect(url_for("users"))


@app.route("/users/create", methods=["GET", "POST"])
@login_required
def create_user():

    if request.method == "POST":

        new_user = User(
            full_name=request.form["full_name"],
            email=request.form["email"],
            password_hash=request.form["password"],  # can upgrade to bcrypt later
            role=request.form["role"],
            status=request.form["status"]
        )

        db.session.add(new_user)
        db.session.commit()

        return redirect(url_for("users"))

    return render_template("create_user.html")


@app.route("/users/edit/<int:id>", methods=["GET", "POST"])
@login_required
def edit_user(id):

    user = User.query.get_or_404(id)

    if request.method == "POST":

        user.full_name = request.form["full_name"]
        user.email = request.form["email"]
        user.role = request.form["role"]
        user.status = request.form["status"]

        db.session.commit()

        return redirect(url_for("users"))

    return render_template("edit_user.html", user=user)

# ------------------------------
# CATEGORIES
# ------------------------------
@app.route("/categories")
@login_required
def categories():
    categories = IntrusionCategory.query.all()
    return render_template("categories.html", categories=categories)

@app.route("/categories/create", methods=["GET", "POST"])
@login_required
def create_category():

    if request.method == "POST":
        new_category = IntrusionCategory(
            category_name=request.form["category_name"],
            severity=request.form["severity"],
            description=request.form["description"]
        )

        db.session.add(new_category)
        db.session.commit()

        return redirect(url_for("categories"))

    return render_template("create_category.html")


@app.route("/categories/edit/<int:id>", methods=["GET", "POST"])
@login_required
def edit_category(id):

    category = IntrusionCategory.query.get_or_404(id)

    if request.method == "POST":
        category.category_name = request.form["category_name"]
        category.severity = request.form["severity"]
        category.description = request.form["description"]

        db.session.commit()

        return redirect(url_for("categories"))

    return render_template("edit_category.html", category=category)


@app.route("/categories/delete/<int:id>", methods=["POST"])
@login_required
def delete_category(id):

    category = IntrusionCategory.query.get_or_404(id)

    db.session.delete(category)
    db.session.commit()

    return redirect(url_for("categories"))

# ------------------------------
# INTRUSIONS
# ------------------------------
@app.route("/intrusions")
@login_required
def intrusions():
    data = IntrusionLog.query.join(IntrusionCategory).order_by(IntrusionLog.detected_at.desc()).all()
    return render_template("intrusions.html", intrusions=data)

@app.route("/intrusions/delete/<int:id>", methods=["POST"])
@login_required
def delete_intrusion(id):

    intrusion = IntrusionLog.query.get_or_404(id)

    db.session.delete(intrusion)
    db.session.commit()

    return redirect(url_for("intrusions"))


# ==============================
# APP START
# ==============================
if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    #start_generator(app)
    socketio.run(app, debug=True)