# 案件データの入力チェック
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