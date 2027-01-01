# ScoreSense｜第 17 章｜串接家教版前處理與標註
# 學生版：依序完成 TODO，保留函式名稱與參數。

# TODO 1：等第 17 章再寫。匯入 cv2、Path、preprocess_image、run_omr、annotate_musicxml。
# TODO 2：建立 output，讀取 samples/test11.png。讀不到就停止。
# TODO 3：呼叫 preprocess_image，檢查 ok。失敗時顯示 message 並停止。
# TODO 4：把 gray 存成 output/gray.png，檢查是否成功。
# TODO 5：把灰階圖路徑傳給 run_omr，印出樂譜路徑。
# TODO 6：使用 solfege 標註並存為 output/result.musicxml，印出標註數。

from pathlib import Path
import cv2
from preprocessing.preprocess import preprocess_image
from omr import run_omr
from musicxml import annotate_musicxml

Path("output").mkdir(exist_ok=True)
photo = "materials/omr_demo.png"

image = cv2.imread(photo)
if image is None:
    raise SystemExit("讀不到照片，請檢查檔名")
result = preprocess_image(image)
if not result["ok"]:
    raise SystemExit(result["message"])
gray = result["gray"]

if not cv2.imwrite("output/gray.png", gray):
    raise SystemExit("灰階圖儲存失敗")
score = run_omr("output/gray.png")
print("辨識檔", score)
count = annotate_musicxml(score, "output/result.musicxml", "solfege")
print("新增標籤數", count)
