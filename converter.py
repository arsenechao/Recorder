# ScoreSense｜第 10 章｜固定唱名轉換
# 學生版：依序完成 TODO，保留函式名稱與參數。

# TODO 1：建立 solfege、number、zhuyin 三張字典，鍵為 C D E F G A B。
# TODO 2：依序對應 Do Re Mi Fa Sol La Si、字串 1 到 7、ㄉㄛ ㄖㄟ ㄇㄧ ㄈㄚ ㄙㄛ ㄌㄚ ㄒㄧ。
# TODO 3：定義 convert_note(step, mode="solfege")。
# TODO 4：用 if 選表，再用 .get() 查 step。未知音名或模式回傳空字串。
# TODO 5：用 check_note.py 測試，不在這裡直接印結果。

solfege = {"C":"Do", "D":"Re", "E":"Mi", "F":"Fa", "G":"Sol", "A":"La", "B":"Si"}
number = {"C":"1", "D":"2", "E":"3", "F":"4", "G":"5", "A":"6", "B":"7"}
zhuyin = {"C":"ㄉㄛ", "D":"ㄖㄟ", "E":"ㄇㄧ", "F":"ㄈㄚ", "G":"ㄙㄛ", "A":"ㄌㄚ", "B":"ㄒㄧ"}

def convert_note(step, mode="solfege"):
    # 每次只選一張表。找不到的音名用空字串表示。
    if mode == "number":
        return number.get(step, "")
    if mode == "zhuyin":
        return zhuyin.get(step, "")
    if mode == "solfege":
        return solfege.get(step, "")
    # 模式拼錯時也不加標籤。
    return ""
