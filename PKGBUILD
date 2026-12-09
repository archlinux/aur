# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dezoomify-bin
pkgver=26.12.8
pkgrel=1
pkgdesc="Download full-resolution images from zoomable image viewers"
arch=('x86_64')
url="https://github.com/dezoomify/dezoomify"
license=('GPL-3.0-only')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dezoomify-cli-v${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('77c8972bf647fb4a03e7b2e0b22b1837afbadc3c77294dac5052f4e3ea0713e3')

package() {
  install -Dm755 "dezoomify-cli" "${pkgdir}/usr/bin/dezoomify-cli"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
