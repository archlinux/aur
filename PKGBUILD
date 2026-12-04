# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=tinymist
pkgname=tinymist-viewer-bin
pkgver=0.15.14
pkgrel=1
pkgdesc="Standalone native preview client for Tinymist (Typst language server)"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/Myriad-Dreamin/tinymist"
license=('Apache-2.0')
depends=('libgcc')
provides=("tinymist-viewer=$pkgver")
conflicts=('tinymist-viewer')
options=('!debug')
source=("LICENSE-$pkgver::https://raw.githubusercontent.com/Myriad-Dreamin/$_pkgname/v$pkgver/LICENSE")
source_x86_64=("tinymist-viewer-$pkgver-x86_64.tar.gz::https://github.com/Myriad-Dreamin/$_pkgname/releases/download/v$pkgver/tinymist-viewer-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("tinymist-viewer-$pkgver-aarch64.tar.gz::https://github.com/Myriad-Dreamin/$_pkgname/releases/download/v$pkgver/tinymist-viewer-aarch64-unknown-linux-gnu.tar.gz")
source_armv7h=("tinymist-viewer-$pkgver-armv7.tar.gz::https://github.com/Myriad-Dreamin/$_pkgname/releases/download/v$pkgver/tinymist-viewer-armv7-unknown-linux-gnueabihf.tar.gz")
sha256sums=('a9f29769fd3a7ee2976e6e161a93e16461fa305c088c4806242e50ec8ef86bce')
sha256sums_x86_64=('d1d7e1f9ec79ab6f53e2a3526d83225a41f9227739f7c034b1ac838d972cee5e')
sha256sums_aarch64=('964262c1efa4ce3a402881a6b64a19e57a80e3043857808f0695f4e2baf22237')
sha256sums_armv7h=('09e261caa6517e00b371855cdf8a8429ebe51afe0d84821270c21ec820601c75')

package() {
  cd "$srcdir"

  install -Dm755 tinymist-viewer-*-unknown-linux-*/tinymist-viewer "$pkgdir/usr/bin/tinymist-viewer"
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
