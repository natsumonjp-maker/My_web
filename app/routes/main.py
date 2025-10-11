from flask import Blueprint, render_template, redirect, url_for, current_app, request, flash
from flask_login import current_user, login_required
from app.forms.auth_forms import RegisterForm, LoginForm
from app.models.book import Book
from app.models.user import db

main_bp = Blueprint("main", __name__)


@main_bp.route("/", methods=["GET"])
def index():
    register_form = RegisterForm()
    login_form = LoginForm()
    return render_template("index.html", register_form=register_form, login_form=login_form)


@main_bp.route("/mypage", methods=["GET", "POST"])
@login_required
def mypage():
    if request.method == "POST":
        title = request.form["title"]
        author = request.form["author"]
        cover_url = request.form["cover_url"]

        book = Book(title=title, author=author, cover_url=cover_url, user_id=current_user.id)
        db.session.add(book)
        db.session.commit()
        flash("読んだ本を登録しました！", "success")
        return redirect(url_for("main.mypage"))

    books = Book.query.filter_by(user_id=current_user.id).all()
    return render_template("mypage.html", books=books)


@main_bp.route("/routes")
def list_routes():
    lines = []
    for rule in current_app.url_map.iter_rules():
        methods = ",".join(sorted(m for m in rule.methods if m not in {"HEAD", "OPTIONS"}))
        lines.append(f"{rule.rule}  ->  endpoint={rule.endpoint}  methods=[{methods}]")
    return "\n".join(sorted(lines)), 200, {"Content-Type": "text/plain; charset=utf-8"}
