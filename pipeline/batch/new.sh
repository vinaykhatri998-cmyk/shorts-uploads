#!/bin/bash
# usage: new.sh slug
mkdir -p /home/claude/batch/$1 && cd /home/claude/batch/$1 && cp ../_base/* . && ln -sf /opt/kokoro/kokoro-v1.0.onnx /opt/kokoro/voices-v1.0.bin . && echo ok
