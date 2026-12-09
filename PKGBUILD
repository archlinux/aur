# Maintainer: Kevin Boss <4927587+kevinboss@users.noreply.github.com>
pkgname=haus-bin
pkgver=0.13.0
pkgrel=1
pkgdesc="Command-line interface for Home Assistant"
arch=('x86_64')
url="https://github.com/kevinboss/haus"
license=('GPL-3.0-or-later')
provides=('haus')
conflicts=('haus')
options=('!strip')
source_x86_64=("${url}/releases/download/v${pkgver}/haus-v${pkgver}-linux-x64.tar.gz")
sha256sums_x86_64=('7018834f3f3c30f18787db5cc0416345ee9bb442bf0a472af2ebcf2104a3617b')

package() {
  install -Dm755 "${srcdir}/haus-v${pkgver}-linux-x64/Haus" "${pkgdir}/usr/bin/haus"
}
