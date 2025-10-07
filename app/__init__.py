from flask import Flask
from my_web.app.config import Config
from my_web.app.models.user import db
from my_web.app.routes.auth import auth_bp
from my_web.app.routes.main import main_bp  # ✅ 追加！

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # データベース初期化
    db.init_app(app)

    # Blueprint登録
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)  # ✅ 追加！

    return app
