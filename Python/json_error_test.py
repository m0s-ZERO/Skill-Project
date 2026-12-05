import json

try:
    with open("works_error_test.json", "r", encoding="utf-8") as file:
        works = json.load(file)

except json.JSONDecodeError:
    print("JSONファイルの形式が正しくありません")
    works = []

print(works)