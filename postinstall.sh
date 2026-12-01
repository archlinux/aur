#!/bin/sh
# DKMS 装完之后跑, 由 zz-matebook-e-dsi-initramfs.hook 触发。
#
# 两件事:
#
# 1. 兜住 DKMS 的一个静默失败。安装前 dkms 会比对内核树里的同名模块与自己
#    编出来的, 若判定"已经装了同样的东西"就拒绝安装, 状态停在 built ——
#    此时实际生效的仍是原版 i915, 而 dkms status 不报错, 极难察觉。
#    对本包这种「就是要替换树内模块」的场景, built 而未 installed 一律
#    用 --force 补装。
#
# 2. 重建 initramfs。mkinitcpio 的 kms hook 默认把 i915 打进 initramfs,
#    直接开机时内核在约 1.4 秒就从那里加载它, 只更新 /usr/lib/modules 无效。
set -eu

PKG=matebook-e-dsi

if command -v dkms >/dev/null 2>&1; then
	dkms status -m "$PKG" 2>/dev/null | while IFS= read -r line; do
		case "$line" in
		*": built"*) ;;
		*) continue ;;
		esac
		# 形如: matebook-e-dsi/1.0.0, 7.2.2-arch1-1, x86_64: built
		mv=$(echo "$line" | sed 's|,.*||')
		kv=$(echo "$line" | sed 's|^[^,]*, *||; s|,.*||')
		[ -n "$mv" ] && [ -n "$kv" ] || continue
		echo "==> $mv 已编译但未安装到内核 $kv, 用 --force 补装"
		dkms install --force "$mv" -k "$kv" || true
	done
fi

if command -v mkinitcpio >/dev/null 2>&1; then
	exec mkinitcpio -P
elif command -v dracut-rebuild >/dev/null 2>&1; then
	exec dracut-rebuild
else
	echo "==> 未找到 mkinitcpio/dracut, 请手动重建 initramfs"
fi
