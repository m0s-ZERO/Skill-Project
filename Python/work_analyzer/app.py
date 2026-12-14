from flask import Flask, render_template, request, abort
import json
import os
import logging
from logging.handlers import RotatingFileHandler
from dotenv import load_dotenv

# .envファイルを読み込む
load_dotenv()

app = Flask(__name__)

# 実行環境を取得
ENV = os.environ.get("APP_ENV", "production")

# 秘密鍵を取得
SECRET_KEY = os.environ.get("SECRET_KEY")

if not SECRET_KEY:
    raise RuntimeError("SECRET_KEYが設定されていません")

# Flaskの設定
app.config.update(
    SECRET_KEY=SECRET_KEY,
    DEBUG=ENV == "development"
)

# 開発環境と本番環境の設定を切り替える
app.config["DEBUG"] = ENV == "development"

app.config["JSON_AS_ASCII"] = False

# app.py が保存されているフォルダ
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ログファイルの保存先
LOG_FILE = os.path.join(BASE_DIR, "app.log")

# ログ設定
file_handler = RotatingFileHandler(
    LOG_FILE,
    maxBytes=1024 * 1024, # 1MB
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

# JSONファイルの場所
DATA_FILE = os.path.join(BASE_DIR, "works.json")

# JSONファイルから案件データを読み込む
def load_works():

    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        logging.warning("JSONファイルが見つかりません")
        return []

    except json.JSONDecodeError:
        logging.warning("JSONファイルの形式が正しくありません")
        return []

# JSONファイルに案件データを保存する
def save_works():

    temp_file = DATA_FILE + ".tmp"

    try:
        with open(temp_file, "w", encoding="utf-8") as file:
            json.dump(works, file, ensure_ascii=False, indent=4)

        os.replace(temp_file, DATA_FILE)

    except (OSError, TypeError):
        logging.exception("案件データの保存中にエラーが発生しました")

        if os.path.exists(temp_file):
            try:
                os.remove(temp_file)
            except OSError:
                logging.exception("一時ファイルの削除に失敗しました")

works = load_works()

@app.route("/", methods=["GET", "POST"])
def home():

    error = None

    if request.method == "POST":
        name = request.form.get("name", "")
        price = request.form.get("price", "")
        category = request.form.get("category", "")

        error, price = validate_work(name, price, category)

        if error is None:
            work = {
                "name": name.strip(),
                "price": price,
                "category": category.strip()
            }

            works.append(work)
            save_works()

            logging.info(f"案件を登録しました: {work['name']}")

    return render_template(
        "index.html",
        works=works,
        error=error
    )

@app.route("/edit/<int:index>")
def edit(index):

    if index < 0 or index >= len(works):
        abort(404)

    work = works[index]

    return render_template(
        "edit.html",
        work=work,
        index=index
    )

@app.route("/update/<int:index>", methods=["POST"])
def update(index):

    if index < 0 or index >= len(works):
        abort(404)

    name = request.form.get("name", "")
    price = request.form.get("price", "")
    category = request.form.get("category", "")

    error, price = validate_work(name, price, category)

    if error:
        return error

    works[index] = {
        "name": name.strip(),
        "price": price,
        "category": category.strip()
    }

    save_works()

    logging.info(f"案件を更新しました: {works[index]['name']}")

    return render_template(
        "index.html",
        works=works
    )

@app.route("/delete/<int:index>", methods=["POST"])
def delete(index):

    if index < 0 or index >= len(works):
        abort(404)

    deleted_work = works.pop(index)

    save_works()

    logging.info(f"案件を削除しました: {deleted_work['name']}")

    return render_template(
        "index.html",
        works=works
    )

@app.errorhandler(404)
def not_found(error):

    return render_template(
        "error.html",
        error_code=error.code,
        error_name=error.name,
        error_description=error.description
    ), 404

@app.errorhandler(405)
def method_not_allowed(error):

    return render_template(
        "error.html",
        error_code=error.code,
        error_name=error.name,
        error_description=error.description
    ), 405

@app.errorhandler(500)
def internal_server_error(error):

    logging.error(
        "500 Internal Server Errorが発生しました: %s",
        error
    )

    return render_template(
        "error.html",
        error_code=error.code,
        error_name=error.name,
        error_description=error.description
    ), 500

@app.route("/test-error")
def test_error():

    try:
        number = 10 / 0

    except ZeroDivisionError:
        logging.exception("ゼロ除算エラーが発生しました")
        abort(500)

    return str(number)

def validate_work(name, price, category):

    name = name.strip()
    price = price.strip()
    category = category.strip()

    if not name:
        return "案件名を入力してください", None

    if not category:
        return "カテゴリーを選択してください", None

    try:
        price = int(price)

        if price <= 0:
            return "金額は1以上で入力してください", None

    except ValueError:
        return "金額は数値で入力してください", None

    return None, price

logging.info("Work Analysis Appを起動しました")
if __name__ == "__main__":
    logging.debug("デバッグ情報")
    logging.info("アプリが起動しました")
    logging.warning("注意が必要です")
    logging.error("エラーが発生しました")
    logging.critical("重大なエラーが発生しました")

    app.run(debug=app.config["DEBUG"])