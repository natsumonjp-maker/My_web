#!/usr/bin/env python3
"""
テスト用の本のデータを追加するスクリプト
"""

import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from my_web.app import create_app
from my_web.app.models.user import db
from my_web.app.models.book import Book


def add_test_books():
    app = create_app()

    with app.app_context():
        # データベーステーブルを作成
        db.create_all()

        # 既存のデータをクリア（テスト用）
        Book.query.delete()

        # テスト用の本のデータを追加
        test_books = [
            Book(title="Python基礎編", author="山田太郎"),
            Book(title="Python応用編", author="山田太郎"),
            Book(title="JavaScript入門", author="佐藤花子"),
            Book(title="プログラミング入門", author="田中一郎"),
            Book(title="データベース設計", author="鈴木次郎"),
            Book(title="Web開発の基礎", author="高橋三郎"),
            Book(title="機械学習入門", author="伊藤四郎"),
            Book(title="Pythonで学ぶAI", author="山田太郎"),
        ]

        for book in test_books:
            db.session.add(book)

        db.session.commit()
        print(f"{len(test_books)}冊のテスト用の本を追加しました！")


if __name__ == "__main__":
    add_test_books()
