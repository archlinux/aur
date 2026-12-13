# Maintainer: Locotir <locotir at users dot noreply dot github dot com>

pkgname=nexo-bin
pkgver=20261213.083106
pkgrel=1
_commit=a6f3512
pkgdesc='Terminal coding agent for multiple model providers'
arch=('x86_64' 'aarch64')
url='https://github.com/Locotir/nexo'
license=('Apache-2.0')
provides=('nexo')
conflicts=('nexo')
options=('!strip')
source_x86_64=("nexo-linux-x86_64::${url}/releases/download/build-${_commit}/nexo-linux-x86_64")
source_aarch64=("nexo-linux-aarch64::${url}/releases/download/build-${_commit}/nexo-linux-aarch64")
sha256sums_x86_64=('72b0e3ece63f2b5659f2e1ee185c0c1999493783742d41198bd30670fe01f0e1')
sha256sums_aarch64=('b5f3ec3c6dda512794dd2f8098906d54d9f006bae1be1710098da9e505dbadd9')

package() {
  install -Dm755 "$srcdir/nexo-linux-$CARCH" "$pkgdir/usr/bin/nexo"
}
