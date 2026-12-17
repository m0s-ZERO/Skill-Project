from flask import Blueprint, render_template, request, abort
import logging

from models import load_works, save_works
from utils import validate_work


# Blueprintの作成
main = Blueprint("main", __name__)

# 案件データの読み込み
works = load_works()


@main.route("/", methods=["GET", "POST"])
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
            save_works(works)

            logging.info(f"案件を登録しました: {work['name']}")

    return render_template("index.html", works=works, error=error)

@main.route("/edit/<int:index>")
def edit(index):

    if index < 0 or index >= len(works):
        abort(404)

    work = works[index]

    return render_template("edit.html", work=work, index=index)

@main.route("/update/<int:index>", methods=["POST"])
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

    save_works(works)

    logging.info(f"案件を更新しました: {works[index]['name']}")

    return render_template("index.html", works=works)

@main.route("/delete/<int:index>", methods=["POST"])
def delete(index):

    if index < 0 or index >= len(works):
        abort(404)

    deleted_work = works.pop(index)

    save_works(works)

    logging.info(f"案件を削除しました: {deleted_work['name']}")

    return render_template("index.html", works=works)

@main.errorhandler(404)
def not_found(error):

    return render_template(
        "error.html",
        error_code=error.code,
        error_name=error.name,
        error_description=error.description
    ), 404

@main.errorhandler(405)
def method_not_allowed(error):

    return render_template(
        "error.html",
        error_code=error.code,
        error_name=error.name,
        error_description=error.description
    ), 405

@main.errorhandler(500)
def internal_server_error(error):

    logging.error("500 Internal Server Errorが発生しました: %s", error)

    return render_template(
        "error.html",
        error_code=error.code,
        error_name=error.name,
        error_description=error.description
    ), 500

@main.route("/test-error")
def test_error():

    try:
        number = 10 / 0

    except ZeroDivisionError:
        logging.exception("ゼロ除算エラーが発生しました")
        abort(500)

    return str(number)

# BlueprintをFlaskアプリに登録する
def register_blueprints(app):

    app.register_blueprint(main)