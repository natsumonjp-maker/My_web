class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///app.db'  # SQLiteファイルを使う例
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = 'your-secret-key'  # すでにある場合はそのままでOK
