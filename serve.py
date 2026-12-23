#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PTA 本地部署静态服务：在标准 http.server 基础上强制 UTF-8 字符集。

Python 自带的 `python -m http.server` 对 .js / .html 只返回 `text/javascript`、
`text/html`，不带 charset；中文 Windows 上的 Edge / Chrome 直接打开脚本地址时会按
GBK 猜测编码，导致页面中文显示成乱码。本脚本为文本类文件补上 `; charset=utf-8`。
"""
import os
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8977

UTF8_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".htm": "text/html; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".mjs": "text/javascript; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".txt": "text/plain; charset=utf-8",
    ".md": "text/markdown; charset=utf-8",
}


class Utf8Handler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, **UTF8_TYPES}

    def end_headers(self):
        # 本地开发用：禁用缓存，改完脚本刷新即可看到新版
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    handler = partial(Utf8Handler, directory=ROOT)
    httpd = ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    print(f"Serving {ROOT} at http://127.0.0.1:{PORT}/ (UTF-8)")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
