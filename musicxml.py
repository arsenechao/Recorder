# ScoreSense｜第 13 章｜新增唱名並另存樂譜
# 學生版：依序完成 TODO，保留函式名稱與參數。

# TODO 1：匯入 ElementTree（簡稱 ET）和 converter 的 convert_note。
# TODO 2：定義 annotate_musicxml(source, target, mode="solfege")。
# TODO 3：讀入來源，計數從 0 開始，逐一找 note。
# TODO 4：讀 pitch/step，跳過休止符。用 convert_note 取得標籤，空字串也跳過。
# TODO 5：用 ET.SubElement 在 note 下建 lyric，再在 lyric 下建 text，把標籤放入 .text。計數加一。
# TODO 6：迴圈結束後用 UTF-8 寫到 target，回傳計數。不要覆蓋原譜。
