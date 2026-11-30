# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dezoomify-bin
pkgver=26.11.29
pkgrel=1
pkgdesc="Download full-resolution images from zoomable image viewers"
arch=('x86_64')
url="https://github.com/dezoomify/dezoomify"
license=('GPL-3.0-only')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dezoomify-cli-v${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('9afd87e0f0f28338d95369cb14a59e558fff23f45340c82a3cfd0cb1a23b26f1')

package() {
  install -Dm755 "dezoomify-cli" "${pkgdir}/usr/bin/dezoomify-cli"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
