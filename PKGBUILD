# Maintainer: Kevin Boss <4927587+kevinboss@users.noreply.github.com>
pkgname=haus-bin
pkgver=0.16.0
pkgrel=1
pkgdesc="Command-line interface for Home Assistant"
arch=('x86_64')
url="https://github.com/kevinboss/haus"
license=('GPL-3.0-or-later')
provides=('haus')
conflicts=('haus')
options=('!strip')
source_x86_64=("${url}/releases/download/v${pkgver}/haus-v${pkgver}-linux-x64.tar.gz")
sha256sums_x86_64=('04d8fc89effea4316126adc246ad9026eba0f88932e401cfe00ea2a9b2ecc16b')

package() {
  install -Dm755 "${srcdir}/haus-v${pkgver}-linux-x64/haus" "${pkgdir}/usr/bin/haus"
}
