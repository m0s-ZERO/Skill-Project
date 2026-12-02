import json

works = [
    {"name": "m0s Hair", "price": 50000},
    {"name": "m0s MOVIE", "price": 50000},
    {"name": "m0s Table", "price": 35000}
]

# JSONファイルに保存
with open("works_test.json", "w", encoding="utf-8") as file:
    json.dump(works, file, ensure_ascii=False, indent=4)

# JSONファイルから読み込み
with open("works_test.json", "r", encoding="utf-8") as file:
    loaded_works = json.load(file)

print(loaded_works)

# 読み込んだデータを追加
loaded_works.append({
    "name": "Weather App",
    "price": 20000
})

# 追加後のデータを表示
print("追加後の案件一覧：")
for work in loaded_works:
    print(work["name"], work["price"])

    # 追加したデータをJSONファイルに再保存
with open("works_test.json", "w", encoding="utf-8") as file:
    json.dump(loaded_works, file, ensure_ascii=False, indent=4)

print("JSONファイルへの保存が完了しました！")