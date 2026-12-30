# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=s3-proxy-bin
pkgver=5.4.1
pkgrel=1
pkgdesc="S3 reverse proxy with GET, PUT and DELETE and OpenID Connect or Basic authentication"
arch=('x86_64' 'aarch64')
url="https://github.com/oxyno-zeta/s3-proxy"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/s3-proxy_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/s3-proxy_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('1e97f71f8dd7dab90cf843e015921fe9adb6e9dfd56d8d5a540a93ddb4c34038')
sha256sums_aarch64=('4959293b388c04b489831689b72c11d1fb5d315160bf69d4376679e1d48cead7')

package() {
  install -Dm755 "s3-proxy" "${pkgdir}/usr/bin/s3-proxy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
