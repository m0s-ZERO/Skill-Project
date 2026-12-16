import os
from dotenv import load_dotenv

# .envファイルを読み込む
load_dotenv()

# 実行環境を取得
ENV = os.environ.get("APP_ENV", "production")

# 秘密鍵を取得
SECRET_KEY = os.environ.get("SECRET_KEY")

if not SECRET_KEY:
    raise RuntimeError("SECRET_KEYが設定されていません")


# Flaskの設定を管理するクラス
class Config:

    SECRET_KEY = SECRET_KEY

    DEBUG = ENV == "development"