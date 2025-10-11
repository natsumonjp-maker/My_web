from app.models import db

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    author = db.Column(db.String(128), nullable=False)
    cover_url = db.Column(db.String(256))  # 表紙画像URL
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))
