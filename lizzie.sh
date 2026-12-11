#!/bin/bash
data="$HOME/.local/share/lizzie"
mkdir -p "$data"
# Use the network shipped by leela-zero unless the user has put their own in place
# (this also repairs the link left dangling by older packages, which used /usr/local)
if [ ! -e "$data/lznetwork.gz" ]; then
    ln -sfn /usr/share/leela-zero/networks/best-network.gz "$data/lznetwork.gz"
fi
if [ -f "$HOME/.local/share/leela-zero/leelaz_opencl_tuning" ] && [ ! -e "$data/leelaz_opencl_tuning" ]; then
    ln -s "$HOME"/.local/share/leela-zero/leelaz_opencl_tuning "$data"/leelaz_opencl_tuning
fi
cd "$data" && exec java -jar '/usr/share/java/lizzie/lizzie.jar' "$@"
