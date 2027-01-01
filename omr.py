# ScoreSense｜第 16 章｜由 Python 呼叫 oemer
# 學生版：依序完成 TODO，保留函式名稱與參數。

# TODO 1：匯入 Path、tempfile 的 mkdtemp 及 subprocess。
# TODO 2：定義 run_omr(image_path)，先用 resolve 取得完整路徑，檢查圖片存在。
# TODO 3：建立 output，再用 mkdtemp 在裡面建本次專用目錄。
# TODO 4：用 subprocess.run 執行 oemer 和圖片路徑，指定 cwd 及 check=True。
# TODO 5：用 rglob 搜尋 .musicxml 或 .xml，排除 container.xml，回傳第一份樂譜路徑。
# TODO 6：若沒找到就用 FileNotFoundError 提示檢查輸出資料夾。
