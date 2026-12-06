# Maintainer: Alex Krieger <alex@ai-krieger.de>
pkgname=aurelia-tui-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Terminal UI for the Aurelia Steam CLI - browse, install, update, and launch Steam games (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/Drackrath/Aurelia-TUI"
license=('GPL-3.0-only')
depends=('gcc-libs' 'glibc' 'openssl' 'zlib' 'brotli' 'zstd' 'aurelia>=0.3.1')
provides=('aurelia-tui')
conflicts=('aurelia-tui')
source_x86_64=("aurelia-tui-$pkgver-x86_64::$url/releases/download/v$pkgver/aurelia_tui_linux_x86_64")
source_aarch64=("aurelia-tui-$pkgver-aarch64::$url/releases/download/v$pkgver/aurelia_tui_linux_arm64")
sha256sums_x86_64=('3166ff5bc5299fa0c2df023ded9b48bd539f9b17b3e1948d0145b708fbe97714')
sha256sums_aarch64=('fcc53b8d994b99b9e94137d113c03a68c7c6cbd19a2523fd9a46b67be39d92b2')

package() {
  install -Dm755 "$srcdir/aurelia-tui-$pkgver-$CARCH" "$pkgdir/usr/bin/aurelia-tui"
}
