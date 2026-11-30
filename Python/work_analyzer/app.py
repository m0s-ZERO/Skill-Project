
from flask import Flask, render_template, request

app = Flask(__name__)

works = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        price = request.form.get("price", "").strip()
        category = request.form.get("category", "").strip()

        # 案件名のチェック
        if not name:
            return "案件名を入力してください"

        # カテゴリーのチェック
        if not category:
            return "カテゴリーを選択してください"

        # 金額のチェック
        try:
            price = int(price)

            if price <= 0:
                return "金額は1以上で入力してください"

        except ValueError:
            return "金額は数値で入力してください"

        # 案件登録
        work = {
            "name": name,
            "price": price,
            "category": category
        }

        works.append(work)

    return render_template("index.html", works=works)

if __name__ == "__main__":
    app.run(debug=True)
