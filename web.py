"""在專案資料夾執行 python web.py，瀏覽 http://127.0.0.1:8765/"""
import base64
import json
import os
import sys
import threading
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from xml.etree import ElementTree as ET

import cv2
import numpy as np
from preprocessing.preprocess import preprocess_image
from omr import run_omr
from musicxml import annotate_musicxml

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
os.environ["PATH"] = str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"]
busy = threading.Lock()


def encode(data):
    return base64.b64encode(data).decode("ascii")


def recognize(data):
    image = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError("無法讀取圖片，請改用 JPG 或 PNG。")

    # 有紙張外框就拉正，已裁好的掃描圖直接轉灰階。
    result = preprocess_image(image)
    gray = result["gray"] if result["ok"] else cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    Path("output").mkdir(exist_ok=True)
    if not cv2.imwrite("output/gray.png", gray):
        raise OSError("無法儲存灰階圖片")

    score = run_omr("output/gray.png")
    target = score.parent / "result.musicxml"
    count = annotate_musicxml(score, target, "solfege")
    if not count:
        raise ValueError("沒有辨識出可標註的音符，請換一張清楚的樂譜。")

    measures = []
    for bar in ET.parse(target).iter("measure"):
        notes = []
        for note in bar.findall("note"):
            if note.find("rest") is not None:
                notes.append("休")
            elif note.find("lyric/text") is not None:
                notes.append(note.findall("lyric/text")[-1].text)
        if notes:
            measures.append(notes)
    return dict(count=count, bars=measures, xml=encode(target.read_bytes()),
                gray=encode(Path("output/gray.png").read_bytes()))


class Website(BaseHTTPRequestHandler):
    def reply(self, status, data, mime="application/json"):
        if isinstance(data, dict):
            data = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/osmd.js":
            return self.reply(200, Path("vendor/opensheetmusicdisplay.min.js").read_bytes(), "text/javascript; charset=utf-8")
        if self.path != "/":
            return self.send_error(404)
        self.reply(200, Path("index.html").read_bytes(), "text/html; charset=utf-8")

    def do_POST(self):
        if self.path != "/recognize" or self.headers.get("X-ScoreSense") != "1":
            return self.send_error(403)
        size = self.headers.get("Content-Length", "")
        if not size.isdigit() or not 0 < int(size) <= 15 * 1024 * 1024:
            return self.reply(413, dict(error="圖片上限為 15 MB。"))
        if not busy.acquire(False):
            return self.reply(409, dict(error="上一張仍在辨識中，請稍候。"))
        try:
            result = recognize(self.rfile.read(int(size)))
        except ValueError as exc:
            return self.reply(400, dict(error=str(exc)))
        except FileNotFoundError:
            return self.reply(500, dict(error="請確認已安裝 oemer 且有產生 MusicXML。"))
        except Exception:
            traceback.print_exc()
            return self.reply(500, dict(error="辨識失敗，請換一張清晰的樂譜，或檢查終端機訊息。"))
        finally:
            busy.release()
        self.reply(200, result)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8765), Website)
    print("http://127.0.0.1:8765/", flush=True)
    server.serve_forever()
