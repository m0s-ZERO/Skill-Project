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


# 共通設定
class Config:

    SECRET_KEY = SECRET_KEY


# 開発環境用の設定
class DevelopmentConfig(Config):

    DEBUG = True


# 本番環境用の設定
class ProductionConfig(Config):

    DEBUG = False


# 環境に応じて設定クラスを取得
def get_config():

    if ENV == "development":
        return DevelopmentConfig

    return ProductionConfig