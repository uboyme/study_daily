#!/bin/sh
cd "$(dirname "$0")"
if command -v python3 >/dev/null 2>&1; then exec python3 app.py "$@"; fi
if command -v python >/dev/null 2>&1; then exec python app.py "$@"; fi
echo "没有找到 Python 3，请先安装：https://www.python.org/downloads/"
