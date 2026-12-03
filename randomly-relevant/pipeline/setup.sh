#!/bin/bash
# Installs Python deps for make_rr.py (fonts ship in ./fonts). ~10 s.
set -e
pip install --break-system-packages -q pillow numpy
command -v ffmpeg >/dev/null || { echo "ffmpeg missing"; exit 1; }
echo "setup ok"
