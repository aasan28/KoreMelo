import os
from app import create_app

# app/__init__.py で定義した create_app() を呼び出して、
# データベースや各機能（認証・履歴）が全て揃ったアプリ本体を作ります
app = create_app()

if __name__ == "__main__":
    # 開発用サーバーを起動
    # host="127.0.0.1" は自分自身のPCで動かすという意味です
    app.run(host="127.0.0.1", port=5000, debug=True)