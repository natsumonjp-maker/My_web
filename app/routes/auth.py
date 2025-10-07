from flask import Blueprint, render_template, redirect, url_for, flash
from my_web.app.forms.auth_forms import RegisterForm, LoginForm
from my_web.app.models.user import User, db
from flask_login import logout_user, login_required
from flask_login import login_user



auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        existing_user = User.query.filter_by(email=form.email.data).first()
        if existing_user:
            flash('このメールアドレスは既に登録されています。', 'error')
            return render_template('register.html', form=form)

        user = User(nickname=form.nickname.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('登録が完了しました！', 'success')
        return redirect(url_for('auth.login'))

    return render_template('register.html', form=form)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    @auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)  # ✅ ログイン状態を保持
            flash('ログイン成功！', 'success')
            return redirect(url_for('main.index'))
        else:
            flash('メールアドレスまたはパスワードが正しくありません。', 'error')
    return render_template('login.html', form=form)


@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()  # ✅ ログイン状態を解除
    flash('ログアウトしました。', 'success')
    return redirect(url_for('auth.login'))  # ログアウト後はログイン画面へ
