# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nginx-build-bin
pkgver=0.16.37
pkgrel=1
pkgdesc="Seamless nginx builder"
arch=('x86_64' 'aarch64')
url="https://github.com/cubicdaiya/nginx-build"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/nginx-build-linux-amd64-${pkgver}.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/nginx-build-linux-arm64-${pkgver}.tar.gz")
sha256sums_x86_64=('4fbaf806468015cc5666ca356c89ba6fb6a0076d85859332260868d66ac17ea1')
sha256sums_aarch64=('db1b3587c0191cde75514b3078661863e28126ad39ac5a185b802937e44f1bbc')

package() {
  install -Dm755 "nginx-build" "${pkgdir}/usr/bin/nginx-build"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
