# Maintainer: edombek <edombek at yandex dot com>

pkgname=shellrs
pkgver=0.1.23
pkgrel=1
pkgdesc="High-performance native SSH client in Rust, GPU-rendered with GPUI"
arch=('x86_64' 'aarch64')
url="https://github.com/since2006/shell-rs"
license=('GPL-3.0-only')
depends=('gcc-libs' 'fontconfig' 'freetype2' 'libxkbcommon' 'libxkbcommon-x11'
         'wayland' 'libxcb' 'dbus' 'openssl' 'vulkan-icd-loader'
         'hicolor-icon-theme' 'xdg-utils')
makedepends=('base-devel' 'rust' 'cmake' 'clang' 'pkgconf' 'vulkan-headers' 'git')
optdepends=('gnome-keyring: store passwords in the system keyring (Secret Service)'
            'keepassxc: alternative Secret Service provider for the keyring')
source=("shell-rs-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2e3f2b3c49667e25119f0649b1c9076577b0cd7df68c48a5d165a0d0aa12653f')

build() {
  cd "$srcdir/shell-rs-$pkgver"
  # SHELLRS_UPDATE_CHANNEL is intentionally unset: the built-in updater
  # stays off and pacman manages updates. The commit is stamped so bug
  # reports can say exactly what was built.
  export SHELLRS_COMMIT=30311dab68ca6ecd8212fc6d6784a2f80157a0fa
  cargo build --release --locked --bin shellrs
}

package() {
  cd "$srcdir/shell-rs-$pkgver"
  install -Dm755 target/release/shellrs -t "$pkgdir/usr/bin/"
  install -Dm644 packaging/linux/shellrs.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 assets/logo/shellrs.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
  install -Dm644 assets/logo/shellrs.png -t "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/"
}