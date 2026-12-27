#!/bin/bash
# roda.sh teste LARG ALT [args]
cd /tmp/claude-0/s/831870821635/scratchpad/gd/jogo; t=$1;W=$2;H=$3;shift 3
export XDG_DATA_HOME=/tmp/claude-0/s/831870821635/scratchpad/gd/dados_$t$W; mkdir -p $XDG_DATA_HOME
timeout 75 xvfb-run -a -s "-screen 0 ${W}x$((H+10))x24" ../bin/Godot_v4.5-stable_linux.x86_64 --path . --rendering-driver opengl3 --audio-driver Dummy --fixed-fps 60 --resolution ${W}x$H -- --teste=$t "$@" 2>&1 | grep -vE "godot-cpu-note|^$|OpenGL|Godot Engine|V-Sync|set_use_vsync|^ +[0-9]+ \|"
