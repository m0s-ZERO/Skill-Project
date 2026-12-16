import json
import os
import logging

# JSONファイルの場所
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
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
def save_works(works):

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