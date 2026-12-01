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

    return render_template("index.html", works=works)

@app.route("/delete/<int:index>", methods=["POST"])
def delete(index):

    works.pop(index)

    return render_template("index.html", works=works)

if __name__ == "__main__":
    app.run(debug=True)