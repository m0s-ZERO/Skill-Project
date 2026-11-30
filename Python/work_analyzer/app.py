from flask import Flask, render_template, request

app = Flask(__name__)

works = []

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

    return render_template(
        "index.html",
        works=works,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)