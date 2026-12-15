#!/bin/bash
# DKMS PRE_BUILD: fetch pristine ath11k sources matching the target kernel
# from git.kernel.org (~2.5 MB) and apply the channels 12-13 patch.
# If fetching or patching fails, the build fails and the stock module stays.
#
# Based on the DKMS setup by grigorianworks:
# https://bbs.archlinux.org/viewtopic.php?pid=2311612
set -euo pipefail

kver=$1
base=${kver%%-*}   # 7.3.6-arch1-2 -> 7.3.6
tag=v${base%.0}    # 7.3.0 -> v7.3

cd "$(dirname "$0")"

if [ "$(cat ath/ath11k/.ver 2>/dev/null)" != "$tag" ]; then
	B=https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git
	P=drivers/net/wireless/ath
	rm -rf ath && mkdir -p ath/ath11k
	list=$(curl -fsS --retry 3 "$B/tree/$P/ath11k?h=$tag" |
		grep -oE '>([A-Za-z0-9_.-]+\.[ch]|Makefile)<' | tr -d '<>' | sort -u)
	[ -n "$list" ]
	for f in $list; do
		curl -fsS --retry 3 "$B/plain/$P/ath11k/$f?h=$tag" -o "ath/ath11k/$f"
	done
	for f in spectral_common.h testmode_i.h; do
		curl -fsS --retry 3 "$B/plain/$P/$f?h=$tag" -o "ath/$f"
	done
	echo "$tag" > ath/ath11k/.ver
fi

patch -d ath/ath11k -p1 --forward < ath11k-2ghz-ch13.patch
