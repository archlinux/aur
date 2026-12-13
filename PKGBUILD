# Maintainer: Locotir <locotir at users dot noreply dot github dot com>

pkgname=nexo-bin
pkgver=20261212.234858
pkgrel=1
_commit=71db306
pkgdesc='Terminal coding agent for multiple model providers'
arch=('x86_64' 'aarch64')
url='https://github.com/Locotir/nexo'
license=('Apache-2.0')
provides=('nexo')
conflicts=('nexo')
options=('!strip')
source_x86_64=("nexo-linux-x86_64::${url}/releases/download/build-${_commit}/nexo-linux-x86_64")
source_aarch64=("nexo-linux-aarch64::${url}/releases/download/build-${_commit}/nexo-linux-aarch64")
sha256sums_x86_64=('6fc860a235b959f12a71047b7a4c077467fc126516e4bdf93512fa3fdac747b2')
sha256sums_aarch64=('14260d9b7b5f45b88c3796f9f949ead8c73e8bbbcaaefe0e8e51486e2e9ff5c5')

package() {
  install -Dm755 "$srcdir/nexo-linux-$CARCH" "$pkgdir/usr/bin/nexo"
}
