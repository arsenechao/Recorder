# ScoreSense｜第 16 章｜由 Python 呼叫 oemer
# 學生版：依序完成 TODO，保留函式名稱與參數。

# TODO 1：匯入 Path、tempfile 的 mkdtemp 及 subprocess。
# TODO 2：定義 run_omr(image_path)，先用 resolve 取得完整路徑，檢查圖片存在。
# TODO 3：建立 output，再用 mkdtemp 在裡面建本次專用目錄。
# TODO 4：用 subprocess.run 執行 oemer 和圖片路徑，指定 cwd 及 check=True。
# TODO 5：用 rglob 搜尋 .musicxml 或 .xml，排除 container.xml，回傳第一份樂譜路徑。
# TODO 6：若沒找到就用 FileNotFoundError 提示檢查輸出資料夾。

from pathlib import Path
from tempfile import mkdtemp
import subprocess

def run_omr(image_path):
    # 換工作目錄之前先取得絕對路徑。
    image = Path(image_path).resolve()
    if not image.is_file():
        raise FileNotFoundError(image)

    Path("output").mkdir(exist_ok=True)
    # 每次建立新目錄，避免誤讀上次的辨識結果。
    folder = Path(mkdtemp(dir="output", prefix="omr_")).resolve()
    # cwd 是工具執行位置，check=True 會回報執行失敗。
    subprocess.run(["oemer", str(image)], cwd=folder, check=True)

    # 尋找未壓縮的樂譜，略過容器說明檔。
    for path in folder.rglob("*"):
        if path.is_file() and path.suffix.lower() in [".musicxml", ".xml"]:
            if path.name.lower() != "container.xml":
                return path
    raise FileNotFoundError(f"沒有找到未壓縮樂譜，請檢查 {folder}")