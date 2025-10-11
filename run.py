import sys
import os

# プロジェクトルートをPythonパスに追加
project_root = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, project_root)

# 相対インポートを使用
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)
