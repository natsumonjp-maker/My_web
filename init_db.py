#!/usr/bin/env python3
"""
データベースを初期化してテストデータを追加するスクリプト
"""

from app import create_app
from app.models import db
from app.models.user import User
from app.models.book import Book

def init_database():
    app = create_app()

    with app.app_context():
        # データベーステーブルを作成
        db.drop_all()
        db.create_all()
        print("データベーステーブルを作成しました")

        # テストユーザーを作成
        test_user = User(nickname="テスト太郎", email="test@example.com")
        test_user.set_password("testpass")
        db.session.add(test_user)
        db.session.commit()
        print("テストユーザーを追加しました")

        # 既存のBookデータをクリア（念のため）
        Book.query.delete()

        # テスト用の本のデータを追加（user_id を指定）
        test_books = [
            Book(title="Python基礎編", author="山田太郎", cover_url="", user_id=test_user.id),
            Book(title="Python応用編", author="山田太郎", cover_url="", user_id=test_user.id),
            Book(title="JavaScript入門", author="佐藤花子", cover_url="", user_id=test_user.id),
            Book(title="プログラミング入門", author="田中一郎", cover_url="", user_id=test_user.id),
            Book(title="データベース設計", author="鈴木次郎", cover_url="", user_id=test_user.id),
            Book(title="Web開発の基礎", author="高橋三郎", cover_url="", user_id=test_user.id),
            Book(title="機械学習入門", author="伊藤四郎", cover_url="", user_id=test_user.id),
        ]

        for book in test_books:
            db.session.add(book)

        db.session.commit()
        print(f"{len(test_books)}冊のテスト用の本を追加しました")

if __name__ == "__main__":
    init_database()
