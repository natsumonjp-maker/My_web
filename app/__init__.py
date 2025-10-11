from flask import Flask
from app.config import Config
from app.models import db  # ← db を models/__init__.py から統一してインポート
from app.routes.auth import auth_bp
from app.routes.main import main_bp
from app.routes.search import search_bp
from flask_login import LoginManager
from flask_wtf import CSRFProtect

# 拡張機能のインスタンス化
login_manager = LoginManager()
csrf = CSRFProtect()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # 拡張機能の初期化
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    login_manager.login_view = "auth.login"

    @login_manager.user_loader
    def load_user(user_id):
        from app.models.user import User  # ← 遅延インポートで循環参照を防ぐ
        return User.query.get(int(user_id))

    # Blueprint登録
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(search_bp)

    # 診断用ルート（URL重複を避けて /ping に変更）
    @app.route("/ping")
    def _ping():
        return "pong", 200

    @app.route("/routes")
    def _list_routes():
        lines = []
        for rule in app.url_map.iter_rules():
            methods = ",".join(sorted(m for m in rule.methods if m not in {"HEAD", "OPTIONS"}))
            lines.append(f"{rule.rule}  ->  endpoint={rule.endpoint}  methods=[{methods}]")
        return "\n".join(sorted(lines)), 200, {"Content-Type": "text/plain; charset=utf-8"}

    return app
