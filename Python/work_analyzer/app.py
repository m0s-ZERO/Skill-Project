from flask import Flask
import os
import logging
from logging.handlers import RotatingFileHandler

from config import get_config, ENV


# Flaskアプリケーションを生成する関数
def create_app():

    app = Flask(__name__)

    # 環境に応じた設定を読み込む
    app.config.from_object(get_config())

    # app.pyが保存されているフォルダ
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    # ログファイルの保存先
    LOG_FILE = os.path.join(BASE_DIR, "app.log")

    # ログ設定
    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=1024 * 1024,
        backupCount=3,
        encoding="utf-8"
    )

    file_handler.setLevel(logging.INFO)

    file_handler.setFormatter(
        logging.Formatter(
            "%(asctime)s %(levelname)s: %(message)s"
        )
    )

    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)

    # 実行環境をログに記録
    app.logger.info("実行環境: %s", ENV)

    # Blueprintを登録
    from routes import register_blueprints

    register_blueprints(app)

    app.logger.info("Work Analysis Appを起動しました")

    return app


# 直接実行された場合のみアプリケーションを起動
if __name__ == "__main__":

    app = create_app()

    app.logger.info("アプリが起動しました")

    app.run(debug=app.config["DEBUG"])