# Maintainer: Kevin Boss <4927587+kevinboss@users.noreply.github.com>
pkgname=haus-bin
pkgver=0.17.0
pkgrel=1
pkgdesc="Command-line interface for Home Assistant"
arch=('x86_64')
url="https://github.com/kevinboss/haus"
license=('GPL-3.0-or-later')
provides=('haus')
conflicts=('haus')
options=('!strip')
source_x86_64=("${url}/releases/download/v${pkgver}/haus-v${pkgver}-linux-x64.tar.gz")
sha256sums_x86_64=('3ff7cbc678a64fba2255fe41646fda170ed16bbec6e5fee52b9b484d9729e59e')

package() {
  install -Dm755 "${srcdir}/haus-v${pkgver}-linux-x64/haus" "${pkgdir}/usr/bin/haus"
}
