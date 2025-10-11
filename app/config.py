# app/config.py
import os

class Config:
    basedir = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = f'sqlite:///{os.path.join(basedir, "..", "instance", "booklog.db")}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "your-secret-key-here"
    WTF_CSRF_ENABLED = False  # 開発中はFalse、本番ではTrueに
