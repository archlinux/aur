# Maintainer: Kevin Boss <4927587+kevinboss@users.noreply.github.com>
pkgname=haus-bin
pkgver=0.14.0
pkgrel=1
pkgdesc="Command-line interface for Home Assistant"
arch=('x86_64')
url="https://github.com/kevinboss/haus"
license=('GPL-3.0-or-later')
provides=('haus')
conflicts=('haus')
options=('!strip')
source_x86_64=("${url}/releases/download/v${pkgver}/haus-v${pkgver}-linux-x64.tar.gz")
sha256sums_x86_64=('d872d14257ade34fd19348b1661db16ba4c87d65659d9034995bc5bda54455e4')

package() {
  install -Dm755 "${srcdir}/haus-v${pkgver}-linux-x64/haus" "${pkgdir}/usr/bin/haus"
}
