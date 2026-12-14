# Maintainer: czyt <czytcn@gmail.com>

pkgname=iris-screenshot-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="Screenshots of live websites. Minimal interface, powerful engine."
arch=('x86_64')
url="https://github.com/brijr/iris"
license=('MIT')
optdepends=('chromium: headless browser used to capture screenshots')
conflicts=('iris-bin')
_archive="iris-${pkgver}.tar.gz"
source=("${_archive}::https://github.com/brijr/iris/releases/download/v${pkgver}/iris-x86_64-unknown-linux-musl.tar.gz")
sha256sums=('687e31e32c550a5d557828f71ab84e9dc1ff1d21d5af81ad767250aa3caac0f5')

package() {
  install -Dm755 "${srcdir}/iris" "${pkgdir}/usr/bin/iris"
}
