# Maintainer: Allie Bayless <drbayless@gmail.com>
#
# Generated from packaging/aur/PKGBUILD.in by packaging/aur/render-pkgbuild.sh.
# Edit the template in the whatthedock repository, not this file.

pkgname=whatthedock-bin
pkgver=0.1.44
pkgrel=1
pkgdesc="Keyboard-driven terminal UI for Docker, Podman and Compose: logs, problems, safe image updates with rollback, multi-host over SSH"
arch=('x86_64' 'aarch64')
url="https://github.com/allisonhere/whatthedock"
license=('MIT')
provides=("whatthedock=$pkgver")
conflicts=('whatthedock')
optdepends=(
  'docker: manage the local Docker daemon'
  'podman: manage local Podman through its Docker-compatible API socket'
  'docker-compose: Compose features (the docker compose v2 plugin)'
  'openssh: remote systems over SSH'
  'libnotify: desktop notifications from whatthedock watch'
)
# Upstream ships a static, already-stripped binary; re-stripping it only
# produces an empty debug package.
options=('!strip' '!debug')

source=("LICENSE-$pkgver::$url/raw/v$pkgver/LICENSE"
        "whatthedock-256-$pkgver.png::$url/raw/v$pkgver/assets/icon-256.png"
        "whatthedock-512-$pkgver.png::$url/raw/v$pkgver/assets/icon-512.png"
        "whatthedock-$pkgver.desktop::$url/raw/v$pkgver/packaging/linux/whatthedock.desktop")
source_x86_64=("$pkgname-$pkgver-x86_64::$url/releases/download/v$pkgver/whatthedock-v$pkgver-linux-amd64")
source_aarch64=("$pkgname-$pkgver-aarch64::$url/releases/download/v$pkgver/whatthedock-v$pkgver-linux-arm64")
sha256sums=('7ded3abde5f4be92306e0ee24c6db97b1825e4eaa1b8fd473669c521f5a409dd'
            'bb9822f09eabd8ac8053d4a9f1d11f0187d2f429fa3ddcc950c59b26ba996976'
            '3d0e2f9c30749a77e06d3013667c7165b14c8fb4e2d52de0bb9ca97164ab0bb8'
            'a66c28d253071d53e9227d7ac6266b61430aa65427037eab61bf6d9d19baddaf')
sha256sums_x86_64=('88c29bf6b74be5ad082d097d8b49276a75353328ad81e0e89c35ddba1f3d50a9')
sha256sums_aarch64=('9fd0860e18d1a4f09149dd344ea6bf17a21762e2a03cdd866c1f8d9f912422c5')

package() {
  install -Dm755 "$srcdir/$pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/whatthedock"
  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/whatthedock-256-$pkgver.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/whatthedock.png"
  install -Dm644 "$srcdir/whatthedock-512-$pkgver.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/whatthedock.png"
  install -Dm644 "$srcdir/whatthedock-$pkgver.desktop" "$pkgdir/usr/share/applications/whatthedock.desktop"
}
