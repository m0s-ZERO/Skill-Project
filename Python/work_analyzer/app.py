from flask import Flask, render_template, request
import json
import os

app = Flask(__name__)


# JSONファイルの場所
DATA_FILE = os.path.join(os.path.dirname(__file__), "works.json")

# JSONファイルから案件データを読み込む
def load_works():

    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("JSONファイルが見つかりません")
        return []

    except json.JSONDecodeError:
        print("JSONファイルの形式が正しくありません")
        return []

# JSONファイルに案件データを保存する
def save_works():

    temp_file = DATA_FILE + ".tmp"

    try:
        with open(temp_file, "w", encoding="utf-8") as file:
            json.dump(works, file, ensure_ascii=False, indent=4)

        os.replace(temp_file, DATA_FILE)

    except (OSError, TypeError) as e:
        print(f"保存エラー: {e}")

        if os.path.exists(temp_file):
            try:
                os.remove(temp_file)
            except OSError:
                pass

works = load_works()

@app.route("/", methods=["GET", "POST"])
def home():

    error = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        price = request.form.get("price", "").strip()
        category = request.form.get("category", "").strip()

        if not name:
            error = "案件名を入力してください"

        elif not category:
            error = "カテゴリーを選択してください"

        else:
            try:
                price = int(price)

                if price <= 0:
                    error = "金額は1以上で入力してください"

            except ValueError:
                error = "金額は数値で入力してください"

        if error is None:
            work = {
                "name": name,
                "price": price,
                "category": category
            }

            works.append(work)
            save_works()

    return render_template(
        "index.html",
        works=works,
        error=error
    )

@app.route("/edit/<int:index>")
def edit(index):

    work = works[index]

    return render_template(
        "edit.html",
        work=work,
        index=index
    )

@app.route("/update/<int:index>", methods=["POST"])
def update(index):

    name = request.form.get("name", "").strip()
    price = request.form.get("price", "").strip()
    category = request.form.get("category", "").strip()

    if not name:
        return "案件名を入力してください"

    if not category:
        return "カテゴリーを入力してください"

    try:
        price = int(price)

        if price <= 0:
            return "金額は1以上で入力してください"

    except ValueError:
        return "金額は数値で入力してください"

    works[index] = {
        "name": name,
        "price": price,
        "category": category
    }

    save_works()

    return render_template("index.html", works=works)

@app.route("/delete/<int:index>", methods=["POST"])
def delete(index):

    works.pop(index)

    save_works()

    return render_template("index.html", works=works)

if __name__ == "__main__":
    app.run(debug=True)