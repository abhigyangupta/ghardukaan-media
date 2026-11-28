#!/bin/bash
# One-time per session: installs TTS deps and the Kokoro voice model (from npm). ~2 min.
set -e
pip install --break-system-packages -q kokoro-onnx soundfile pillow numpy
D=${KOKORO_DIR:-$HOME/kokoro}; mkdir -p $D/rt $D/shards; cd $D
[ -f kokoro-fp16.onnx ] || { npm pack -q kokoro-fp16-shards@1.0.4 kokoro-local-runtime@0.1.0 >/dev/null
  tar xzf kokoro-local-runtime-0.1.0.tgz -C rt && tar xzf kokoro-fp16-shards-1.0.4.tgz -C shards
  cat shards/package/kokoro-fp16.part{0..9}.bin > kokoro-fp16.onnx; }
fc-list | grep -q Poppins-Bold || echo "WARNING: Poppins fonts missing"
fc-list | grep -qi NotoColorEmoji || echo "WARNING: emoji font missing"
echo "setup ok"
