from flask import Flask, render_template, redirect, url_for, request, flash, jsonify
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import InputRequired, Length, ValidationError
from werkzeug.security import generate_password_hash, check_password_hash

# your models
from models import db, User, QuizScore

# three levels of questions
from data.questions_data import (
    level1_questions,
    level2_questions,
    level3_questions,
)

app = Flask(__name__)
app.config["SECRET_KEY"] = "your-secret-key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["WTF_CSRF_SECRET_KEY"] = "another-secret-key"

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


# -----------------------
# LOGIN MANAGER
# -----------------------
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# -----------------------
# FORMS
# -----------------------
class RegisterForm(FlaskForm):
    username = StringField("Колдонуучунун аты", validators=[
                           InputRequired(), Length(min=4, max=20)])
    password = PasswordField("Сыр сөз", validators=[
                             InputRequired(), Length(min=6, max=80)])
    submit = SubmitField("Катталуу")

    def validate_username(self, username):
        existing_user = User.query.filter_by(username=username.data).first()
        if existing_user:
            raise ValidationError(
                "Бул колдонуучу аты мурунтан бар. Башкасын тандаңыз.")


class LoginForm(FlaskForm):
    username = StringField("Колдонуучунун аты", validators=[
                           InputRequired(), Length(min=4, max=20)])
    password = PasswordField("Сыр сөз", validators=[
                             InputRequired(), Length(min=6, max=80)])
    submit = SubmitField("Кирүү")


# -----------------------
# AUTH ROUTES
# -----------------------
@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        hashed_password = generate_password_hash(
            form.password.data, method="pbkdf2:sha256")
        new_user = User(username=form.username.data, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        flash("Аккаунт түзүлдү! Кирүүңүз.", "success")
        return redirect(url_for("login"))
    return render_template("register.html", form=form)


@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            flash("Сиз ийгиликтүү кирдиңиз!", "success")
            return redirect(url_for("dashboard"))
        flash("Колдонуучу аты же сыр сөз туура эмес.", "danger")
    return render_template("login.html", form=form)


@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Сиз чыгарып салындыңыз.", "info")
    return redirect(url_for("login"))


@app.route("/dashboard")
@login_required
def dashboard():
    # show recent scores by level (optional)
    scores = QuizScore.query.filter_by(user_id=current_user.id).order_by(
        QuizScore.created_at.desc()).all()
    return render_template("dashboard.html", name=current_user.username, scores=scores)


# -----------------------
# PUBLIC ROUTES
# -----------------------
@app.route("/")
def home():
    return render_template("home.html")


@app.route("/biography")
def biography():
    return render_template("biography.html")


@app.route("/search")
def search():
    query = request.args.get("q")
    return render_template("search_results.html", query=query)


@app.route("/users")
def users():
    users_list = User.query.all()
    return "<br>".join([f"ID: {u.id} — {u.username}" for u in users_list])


# -----------------------
# BASICS ROUTES
# -----------------------
@app.route("/basic")
def basic():
    return render_template("basics/basic.html")


@app.route("/power_on_off")
def power_on_off():
    return render_template("basics/power_on_off.html")


@app.route("/mouse_keyboard")
def mouse_keyboard():
    return render_template("basics/mouse_keyboard.html")


@app.route("/desktop_navigation")
def desktop_navigation():
    return render_template("basics/desktop_navigation.html")


@app.route("/applications")
def applications():
    return render_template("basics/applications.html")


@app.route("/files")
def files():
    return render_template("basics/files.html")


@app.route("/usb_devices")
def usb_devices():
    return render_template("basics/usb_devices.html")


@app.route("/printer_usage")
def printer_usage():
    return render_template("basics/printer_usage.html")


@app.route("/internet_basics")
def internet_basics():
    return render_template("basics/internet_basics.html")


@app.route("/google_skills")
def google_skills():
    return render_template("basics/google_skills.html")


@app.route("/internet_safety")
def internet_safety():
    return render_template("basics/internet_safety.html")


@app.route("/email_usage")
def email_usage():
    return render_template("basics/email_usage.html")


@app.route("/social_media")
def social_media():
    return render_template("basics/social_media.html")


@app.route("/multimedia_tools")
def multimedia_tools():
    return render_template("basics/multimedia_tools.html")


@app.route("/office_tools")
def office_tools():
    return render_template("basics/office_tools.html")


@app.route("/online_communication")
def online_communication():
    return render_template("basics/online_communication.html")


@app.route("/data_privacy")
def data_privacy():
    return render_template("basics/data_privacy.html")


@app.route("/software_installation")
def software_installation():
    return render_template("basics/software_installation.html")


@app.route("/basic_troubleshooting")
def basic_troubleshooting():
    return render_template("basics/basic_troubleshooting.html")


# -----------------------
# QUIZ ROUTES (3 levels)
# -----------------------
quiz_levels = {
    1: level1_questions,
    2: level2_questions,
    3: level3_questions,
}


@app.route("/quiz/<int:level>")
@login_required
def quiz(level):
    questions = quiz_levels.get(level)
    if not questions:
        flash("Бул деңгээл табылган жок.", "warning")
        return redirect(url_for("dashboard"))
    return render_template("quiz.html", questions=questions, level=level)


@app.route("/submit-quiz/<int:level>", methods=["POST"])
@login_required
def submit_quiz(level):
    """
    Expects JSON: { "score": <int>, "total": <int> }
    """
    data = request.get_json(silent=True) or {}
    score = int(data.get("score", 0))
    total = int(data.get("total", 0))

    result = QuizScore(
        user_id=current_user.id,
        level=level,
        score=score,
        total_questions=total,
    )
    db.session.add(result)
    db.session.commit()
    return jsonify({"message": f"Score for level {level} saved!"}), 200


# -----------------------
# INTERMEDIATE ROUTES
# -----------------------
@app.route("/intermediate")
def intermediate():
    return render_template("intermediate/intermediate.html")


@app.route("/operating_systems")
def operating_systems():
    return render_template("intermediate/operating_systems.html")


@app.route("/file_management")
def file_management():
    return render_template("intermediate/file_management.html")


@app.route("/keyboard_shortcuts")
def keyboard_shortcuts():
    return render_template("intermediate/keyboard_shortcuts.html")


@app.route("/system_maintenance")
def system_maintenance():
    return render_template("intermediate/system_maintenance.html")


@app.route("/storage_devices")
def storage_devices():
    return render_template("intermediate/storage_devices.html")


@app.route("/web_search")
def web_search():
    return render_template("intermediate/web_search.html")


@app.route("/online_credibility")
def online_credibility():
    return render_template("intermediate/online_credibility.html")


@app.route("/cloud_computing")
def cloud_computing():
    return render_template("intermediate/cloud_computing.html")


@app.route("/online_forms")
def online_forms():
    return render_template("intermediate/online_forms.html")


@app.route("/cookies_and_browsers")
def cookies_and_browsers():
    return render_template("intermediate/cookies_and_browsers.html")


@app.route("/password_security")
def password_security():
    return render_template("intermediate/password_security.html")


@app.route("/phishing_scams")
def phishing_scams():
    return render_template("intermediate/phishing_scams.html")


@app.route("/safe_shopping")
def safe_shopping():
    return render_template("intermediate/safe_shopping.html")


@app.route("/two_factor_auth")
def two_factor_auth():
    return render_template("intermediate/two_factor_auth.html")


@app.route("/device_permissions")
def device_permissions():
    return render_template("intermediate/device_permissions.html")


@app.route("/collaboration_tools")
def collaboration_tools():
    return render_template("intermediate/collaboration_tools.html")


@app.route("/online_learning")
def online_learning():
    return render_template("intermediate/online_learning.html")


@app.route("/ai_tools")
def ai_tools():
    return render_template("intermediate/ai_tools.html")


# -----------------------
# ADVANCED ROUTES
# -----------------------
@app.route("/advanced")
def advanced():
    return render_template("advanced/advanced.html")


@app.route("/intro_programming")
def intro_programming():
    return render_template("advanced/intro_programming.html")


@app.route("/automation_tools")
def automation_tools():
    return render_template("advanced/automation_tools.html")


@app.route("/data_management")
def data_management():
    return render_template("advanced/data_management.html")


@app.route("/database_basics")
def database_basics():
    return render_template("advanced/database_basics.html")


@app.route("/advanced_passwords")
def advanced_passwords():
    return render_template("advanced/advanced_passwords.html")


@app.route("/network_security")
def network_security():
    return render_template("advanced/network_security.html")


@app.route("/ethical_hacking")
def ethical_hacking():
    return render_template("advanced/ethical_hacking.html")


@app.route("/ai_intro")
def ai_intro():
    return render_template("advanced/ai_intro.html")


@app.route("/cloud_services_advanced")
def cloud_services_advanced():
    return render_template("advanced/cloud_services_advanced.html")


@app.route("/digital_ethics")
def digital_ethics():
    return render_template("advanced/digital_ethics.html")


# -----------------------
# ERROR HANDLERS
# -----------------------
@app.errorhandler(404)
def not_found_error(e):
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_error(e):
    return render_template("500.html"), 500


# -----------------------
# MAIN
# -----------------------
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
