from flask import Flask
import os
import logging
from logging.handlers import RotatingFileHandler
from config import Config, ENV

# Flaskアプリの初期化
app = Flask(__name__)

# 設定ファイルを読み込む
app.config.from_object(Config)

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

logging.basicConfig(
    level=logging.INFO,
    handlers=[file_handler]
)


# 実行環境をログに記録
logging.info("実行環境: %s", ENV)

# Blueprintを登録
from routes import main

app.register_blueprint(main)

logging.info("Work Analysis Appを起動しました")

# アプリケーションの起動
if __name__ == "__main__":

    logging.info("アプリが起動しました")

    app.run(debug=app.config["DEBUG"])