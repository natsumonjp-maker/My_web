# routes/search.py
from flask import Blueprint, render_template, request
from app.models.book import Book

search_bp = Blueprint("search", __name__)


@search_bp.route("/search")
def search():
    """検索フォームを表示し、クエリがある場合は検索結果も表示"""
    query = request.args.get("query", "")
    results = []

    if query:
        results = Book.query.filter(
            (Book.title.ilike(f"%{query}%")) | (Book.author.ilike(f"%{query}%"))
        ).all()
        return render_template("search_rasults.html", query=query, results=results)
    else:
        return render_template("search.html")
