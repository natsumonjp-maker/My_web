from flask import Blueprint, render_template, redirect, url_for, flash, current_app, request
from app.forms.auth_forms import RegisterForm, LoginForm
from app.models.user import User, db
from flask_login import logout_user, login_required, login_user

auth_bp = Blueprint("auth", __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    try:
        if form.validate_on_submit():
            existing_user = User.query.filter_by(email=form.email.data).first()
            if existing_user:
                flash("このメールアドレスは既に登録されています。", "error")
                return render_template("register.html", form=form)

            user = User(nickname=form.nickname.data, email=form.email.data)
            user.set_password(form.password.data)
            db.session.add(user)
            db.session.commit()
            login_user(user)
            flash("登録が完了しました！ログインしました。", "success")
            return redirect(url_for("main.mypage"))

        return render_template("register.html", form=form)
    except Exception:
        current_app.logger.exception("/register でエラーが発生しました")
        flash("内部エラーが発生しました。", "error")
        return render_template("register.html", form=form), 500

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    try:
        if form.validate_on_submit():
            user = User.query.filter_by(email=form.email.data).first()
            if user and user.check_password(form.password.data):
                login_user(user)
                flash("ログイン成功！", "success")
                return redirect(url_for("main.mypage"))
            else:
                flash("メールアドレスまたはパスワードが正しくありません。", "error")
        return render_template("login.html", form=form)
    except Exception:
        current_app.logger.exception("/login 処理中にエラーが発生しました")
        flash("内部エラーが発生しました。再度お試しください。", "error")
        return render_template("login.html", form=form), 500

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("ログアウトしました。", "success")
    return redirect(url_for("auth.login"))

@auth_bp.route("/register_test")
def register_test():
    return "OK", 200
