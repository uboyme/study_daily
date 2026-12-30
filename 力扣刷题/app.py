#!/usr/bin/env python3
"""力扣刷题 —— 本地刷题笔记。

用法：python app.py            （默认端口 8766，自动打开浏览器）
      python app.py --port 9000 --no-browser

只用 Python 标准库，数据保存在同目录的 data.json。
每次启动会把上一份数据备份到 backups/ 目录（保留最近 20 份）。
"""
import argparse
import json
import mimetypes
import os
import secrets
import shutil
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

BASE = Path(__file__).resolve().parent
DATA = BASE / "data.json"
INDEX = BASE / "index.html"
BACKUPS = BASE / "backups"
IMAGES = BASE / "images"
STATIC = {"/vendor/": BASE / "vendor", "/images/": IMAGES}  # 编辑器库文件、图片
mimetypes.add_type("text/css", ".css")  # Windows 注册表里的类型有时不对，浏览器会拒绝加载
mimetypes.add_type("text/javascript", ".js")
IMG_TYPES = {"image/png": ".png", "image/jpeg": ".jpg", "image/gif": ".gif", "image/webp": ".webp", "image/svg+xml": ".svg"}
LOCK = threading.Lock()
EMPTY = {"version": 3, "categories": ["力扣"], "topics": [], "questions": []}


def load():
    if not DATA.exists():
        save(EMPTY)
    with DATA.open(encoding="utf-8") as f:
        return json.load(f)


def save(obj):
    tmp = DATA.with_suffix(".json.tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, DATA)  # 原子替换，写一半断电也不会损坏原文件


def current_rev():
    """数据文件的版本号：用修改时间，脚本直接改 data.json 也会让它变化。"""
    return str(DATA.stat().st_mtime_ns) if DATA.exists() else "0"


def backup_on_start():
    if not DATA.exists():
        return
    BACKUPS.mkdir(exist_ok=True)
    shutil.copy2(DATA, BACKUPS / time.strftime("data-%Y%m%d-%H%M%S.json"))
    old = sorted(BACKUPS.glob("data-*.json"))[:-20]
    for p in old:
        p.unlink(missing_ok=True)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):  # 安静一点
        pass

    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        data = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            return self._send(200, INDEX.read_bytes(), "text/html; charset=utf-8")
        if self.path == "/api/data":
            with LOCK:
                obj = load()
                obj["_rev"] = current_rev()
                return self._send(200, json.dumps(obj, ensure_ascii=False))
        path = self.path.split("?", 1)[0]
        for prefix, root in STATIC.items():
            if path.startswith(prefix):
                f = (root / unquote(path[len(prefix):])).resolve()
                if f.is_file() and root.resolve() in f.parents:  # 防止 ../ 跳出目录
                    ctype = mimetypes.guess_type(f.name)[0] or "application/octet-stream"
                    return self._send(200, f.read_bytes(), ctype)
        self._send(404, '{"error":"not found"}')

    def do_POST(self):
        # 粘贴 / 拖进编辑器的图片：存到 images/，返回相对路径，Markdown 里只记路径
        if self.path != "/api/upload":
            return self._send(404, '{"error":"not found"}')
        ext = IMG_TYPES.get(self.headers.get("Content-Type", "").split(";")[0].strip())
        length = int(self.headers.get("Content-Length", 0))
        if not ext or not 0 < length <= 20 * 1024 * 1024:
            return self._send(400, json.dumps({"error": "只支持 20MB 以内的 png/jpg/gif/webp/svg 图片"}, ensure_ascii=False))
        data = self.rfile.read(length)
        IMAGES.mkdir(exist_ok=True)
        name = time.strftime("%Y%m%d-%H%M%S-") + secrets.token_hex(3) + ext
        (IMAGES / name).write_bytes(data)
        self._send(200, json.dumps({"url": "images/" + name}))

    def do_PUT(self):
        if self.path != "/api/data":
            return self._send(404, '{"error":"not found"}')
        try:
            length = int(self.headers.get("Content-Length", 0))
            obj = json.loads(self.rfile.read(length).decode("utf-8"))
            if not isinstance(obj, dict) or not isinstance(obj.get("questions"), list):
                raise ValueError("格式不对：缺少 questions 列表")
        except Exception as e:  # noqa: BLE001
            return self._send(400, json.dumps({"error": str(e)}, ensure_ascii=False))
        # 防覆盖：页面拿着的数据版本必须和文件当前版本一致，否则说明文件在别处被改过
        base = obj.pop("_rev", None)
        with LOCK:
            if base != current_rev():
                msg = "页面版本过旧，请刷新后再操作" if base is None else "数据文件已在别处被修改，请刷新后再操作"
                return self._send(409, json.dumps({"error": msg, "conflict": True}, ensure_ascii=False))
            save(obj)
            rev = current_rev()
        self._send(200, json.dumps({"ok": True, "rev": rev}))


class Server(ThreadingHTTPServer):
    # Windows 上开了地址复用，两个实例能同时绑同一个端口，请求会落到旧实例上；关掉它，端口被占就自动换下一个
    allow_reuse_address = os.name != "nt"


def main():
    ap = argparse.ArgumentParser(description="力扣刷题本地服务")
    ap.add_argument("--port", type=int, default=8766)
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()

    backup_on_start()
    load()
    server = None
    for port in range(args.port, args.port + 20):
        try:
            server = Server(("127.0.0.1", port), Handler)
            break
        except OSError:
            continue
    if server is None:
        sys.exit("找不到可用端口，请用 --port 指定一个")
    url = f"http://127.0.0.1:{server.server_port}/"
    print(f"力扣刷题已启动：{url}")
    print(f"数据文件：{DATA}")
    print("关闭这个窗口（或按 Ctrl+C）即可退出。")
    if not args.no_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n已退出。")


if __name__ == "__main__":
    main()
