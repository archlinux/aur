# Maintainer: Kevin Boss <4927587+kevinboss@users.noreply.github.com>
pkgname=haus-bin
pkgver=0.13.1
pkgrel=1
pkgdesc="Command-line interface for Home Assistant"
arch=('x86_64')
url="https://github.com/kevinboss/haus"
license=('GPL-3.0-or-later')
provides=('haus')
conflicts=('haus')
options=('!strip')
source_x86_64=("${url}/releases/download/v${pkgver}/haus-v${pkgver}-linux-x64.tar.gz")
sha256sums_x86_64=('caa87c6f42232cb36ad2e4c8295e805e0ffa8110dfba834f51d0d2bbc925b166')

package() {
  install -Dm755 "${srcdir}/haus-v${pkgver}-linux-x64/haus" "${pkgdir}/usr/bin/haus"
}
