#!/bin/sh
# Wrapper so the upstream bin/huawei-share resolves its project root from
# /usr/share/huawei-share-linux (BASH_SOURCE inside the real script).
exec /usr/share/huawei-share-linux/bin/huawei-share "$@"
