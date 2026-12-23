# Maintainer: Bingusfan360 <bingusfan360@proton.me>

pkgname=moth-os
pkgver=0.5.0
pkgrel=1
pkgdesc="MOTH OS: bare-metal x86-64 OS in pure MOSS (Root kernel + Lichen OS + Spore 2.0 compositor + Canopy DE)"
arch=('x86_64')
url="https://gitlab.com/Bingusfan360/mahoraga-language"
license=('AGPL-3.0-or-later')
depends=('python>=3.12' 'bash' 'moss-language>=0.5.0')
optdepends=(
  'qemu-system-x86: boot MOTH OS Canopy DE live via moth-os-qemu'
  'grub: build bare-metal GPT and Live ISO images'
  'xorriso: build Live ISO images'
)
options=('!strip' '!debug')
source=("$url/-/archive/v${pkgver}/mahoraga-language-v${pkgver}.tar.gz")
sha256sums=('56af86d29e0e28bda025a0cdbbe9956f20990366982f0dd8d399a3ff0cb35aa5')

build() {
  cd "mahoraga-language-v${pkgver}"
  python3 os/moth_image.py build --out-dir dist/os --os-version "${pkgver}"
  python3 os/moth_image.py pack-update \
    --os "dist/os/lichen-os-${pkgver}.bin" \
    --label "MOTH OS ${pkgver} Canopy DE" \
    --out "dist/os/MOTHUPD.BIN"
}

package() {
  cd "mahoraga-language-v${pkgver}"
  install -Dm644 "dist/os/root-kernel-${pkgver}.elf" "$pkgdir/usr/lib/moth-os/root-kernel.elf"
  install -Dm644 "dist/os/lichen-os-${pkgver}.bin" "$pkgdir/usr/share/moth-os/lichen-os-${pkgver}.bin"
  install -Dm644 "dist/os/moth-disk.img" "$pkgdir/usr/share/moth-os/moth-disk.img"
  install -Dm644 "dist/os/MOTHUPD.BIN" "$pkgdir/usr/share/moth-os/MOTHUPD.BIN"
  install -Dm644 "os/moth_image.py" "$pkgdir/usr/share/moth-os/moth_image.py"
  install -Dm644 "os/fat32_img.py" "$pkgdir/usr/share/moth-os/fat32_img.py"

  install -d "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/moth-os-qemu" <<'WRAP'
#!/usr/bin/env bash
set -euo pipefail
if ! command -v qemu-system-x86_64 >/dev/null 2>&1; then
  echo "moth-os-qemu: install qemu-system-x86 to boot MOTH OS live." >&2
  exit 1
fi
DATA_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/moth-os"
DISK="${DATA_DIR}/moth-disk.img"
mkdir -p "${DATA_DIR}"
if [ "${1:-}" = "--reset" ] || [ ! -f "${DISK}" ]; then
  [ "${1:-}" = "--reset" ] && shift || true
  cp -f /usr/share/moth-os/moth-disk.img "${DISK}"
fi
exec qemu-system-x86_64 \
  -kernel /usr/lib/moth-os/root-kernel.elf \
  -drive "file=${DISK},format=raw,if=ide" \
  -vga std -m 64M -smp 1 "$@"
WRAP
  chmod 755 "$pkgdir/usr/bin/moth-os-qemu"

  cat > "$pkgdir/usr/bin/moth-image" <<'WRAP'
#!/usr/bin/env bash
exec python3 /usr/share/moth-os/moth_image.py "$@"
WRAP
  chmod 755 "$pkgdir/usr/bin/moth-image"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
