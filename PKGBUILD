# Maintainer: Kevin Boss <4927587+kevinboss@users.noreply.github.com>
pkgname=haus-bin
pkgver=0.15.0
pkgrel=1
pkgdesc="Command-line interface for Home Assistant"
arch=('x86_64')
url="https://github.com/kevinboss/haus"
license=('GPL-3.0-or-later')
provides=('haus')
conflicts=('haus')
options=('!strip')
source_x86_64=("${url}/releases/download/v${pkgver}/haus-v${pkgver}-linux-x64.tar.gz")
sha256sums_x86_64=('3a43367a557c61daa3bf24a1b70cc396c0255a4da61c0f0ba25accfe6a26303b')

package() {
  install -Dm755 "${srcdir}/haus-v${pkgver}-linux-x64/haus" "${pkgdir}/usr/bin/haus"
}
