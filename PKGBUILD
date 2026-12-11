# Maintainer: XZram contributors <https://github.com/asafelobotomy/XZram>
# AUR package source — push PKGBUILD + .SRCINFO to aur.archlinux.org/xzram.git
#
# Local checkout builds use the repo-root PKGBUILD (it builds from the checkout), not this file.

pkgbase=xzram
pkgname=('xzram' 'xzram-gui')
pkgver=0.7.13
pkgrel=1
pkgdesc="Cross-distro Linux swap management (zram, swap files, sysctl tuning)"
arch=('x86_64' 'aarch64')
url="https://github.com/asafelobotomy/XZram"
license=('GPL-3.0-or-later')
makedepends=('rust' 'cargo' 'cmake' 'qt6-base' 'polkit' 'systemd' 'util-linux')
_srcname=XZram
# GitHub source archives for tag v$pkgver extract to XZram-$pkgver (leading v stripped).
source=("$_srcname-$pkgver.tar.gz::https://github.com/asafelobotomy/XZram/archive/refs/tags/v$pkgver.tar.gz")
# Pinned from the published v$pkgver tag archive (release CI: scripts/ci-aur-package.sh
# AUR_MODE=release). Re-pin on every version bump.
sha256sums=('d02f379ecc1848d7c381df2eef57e11fa34991e9dba59f32bd3ec66b9df903e3')

conflicts+=('uq<0.3.41')  # uq-compat: from uQ's compat/family.toml

prepare() {
  cd "$_srcname-$pkgver"
  export CARGO_HOME="${CARGO_HOME:-$srcdir/cargo-home}"
  export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$srcdir/target}"
  local host
  host="$(rustc -vV | sed -n 's/^host: //p')"
  cargo fetch --locked --target "$host"
}

build() {
  cd "$_srcname-$pkgver"
  export CARGO_HOME="${CARGO_HOME:-$srcdir/cargo-home}"
  export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$srcdir/target}"
  cargo build --release --locked --offline
  cmake -S gui -B build-gui
  cmake --build build-gui
}

package_xzram() {
  depends=('polkit' 'systemd' 'util-linux')
  optdepends=(
    'zram-generator: zram swap via zram-generator'
    'btrfs-progs: swapfiles on btrfs'
    'xzram-gui: Qt6 desktop GUI'
    'uq: the Memory and swap page in uQ Settings'
  )
  pkgdesc="CLI, helper, and D-Bus daemon for Linux swap management"
  install=xzram.install

  cd "$_srcname-$pkgver"
  local target="${CARGO_TARGET_DIR:-$srcdir/target}"
  install -Dm755 "$target/release/xzram" "$pkgdir/usr/bin/xzram"
  # Arch has no /usr/libexec: the helper and daemon go in /usr/lib/xzram, and the
  # polkit policy, D-Bus service and unit that name them are pointed there below.
  install -Dm755 "$target/release/xzram-helper" "$pkgdir/usr/lib/xzram/xzram-helper"
  install -Dm755 "$target/release/xzramd" "$pkgdir/usr/lib/xzram/xzramd"
  install -Dm644 data/io.github.xzram.policy "$pkgdir/usr/share/polkit-1/actions/io.github.xzram.policy"
  install -Dm644 data/bash-completion/xzram "$pkgdir/usr/share/bash-completion/completions/xzram"
  install -Dm644 data/io.github.XZram.service "$pkgdir/usr/lib/systemd/system/xzramd.service"
  install -Dm644 data/io.github.XZram.conf "$pkgdir/usr/share/dbus-1/system.d/io.github.XZram.conf"
  install -Dm644 data/dbus-1/system-services/io.github.XZram1.service \
    "$pkgdir/usr/share/dbus-1/system-services/io.github.XZram1.service"
  sed -i 's|/usr/libexec/|/usr/lib/xzram/|g' \
    "$pkgdir/usr/share/polkit-1/actions/io.github.xzram.policy" \
    "$pkgdir/usr/lib/systemd/system/xzramd.service" \
    "$pkgdir/usr/share/dbus-1/system-services/io.github.XZram1.service"
  if grep -rq /usr/libexec "$pkgdir/usr/share/polkit-1" "$pkgdir/usr/lib/systemd" "$pkgdir/usr/share/dbus-1"; then
    echo "a packaged file still names /usr/libexec" >&2
    return 1
  fi
  install -Dm644 docs/SCOPE.md "$pkgdir/usr/share/doc/xzram/SCOPE.md"
  install -Dm644 docs/SNAPSHOTS.md "$pkgdir/usr/share/doc/xzram/SNAPSHOTS.md"
  install -Dm644 -t "$pkgdir/usr/share/uq/settings/pages/xzram" uq/pages/xzram/*
  install -Dm644 -t "$pkgdir/usr/share/uq/diag" uq/diag/xzram.toml
}

package_xzram-gui() {
  depends=("xzram=$pkgver-$pkgrel" 'qt6-base' 'hicolor-icon-theme')
  pkgdesc="Qt6 GUI for XZram swap management"

  cd "$_srcname-$pkgver"
  install -Dm755 build-gui/xzram-qt/xzram-qt "$pkgdir/usr/bin/xzram-qt"
  install -Dm644 data/io.github.XZram.desktop "$pkgdir/usr/share/applications/io.github.XZram.desktop"
  install -Dm644 data/io.github.XZram.metainfo.xml "$pkgdir/usr/share/metainfo/io.github.XZram.metainfo.xml"
  for size in 32x32 48x48 64x64 128x128 256x256 512x512; do
    install -Dm644 "data/icons/hicolor/${size}/apps/io.github.XZram.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}/apps/io.github.XZram.png"
  done
  install -Dm644 docs/GUI-PHASE2.md "$pkgdir/usr/share/doc/xzram-gui/GUI-PHASE2.md"
}
