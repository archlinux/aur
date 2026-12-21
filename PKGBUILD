# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=allinssl-bin
pkgver=1.1.5
pkgrel=1
pkgdesc="AllinSSL SSLAllinSSL is an all-in-one SSL certificate lifecycle management tool that integrates certificate application, management, deployment, and monitoring"
arch=('x86_64' 'aarch64')
url="https://github.com/allinssl/allinssl"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/allinssl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/allinssl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('4ff55677ed0b356d19f601ea90a9b345f38006db511fbbbdbb3d3120a0275811')
sha256sums_aarch64=('8391adcfcec01f03911b4f874e0a7fe80dcae7eb696c720ee55e80c1646d72a3')

package() {
  install -Dm755 "allinssl" "${pkgdir}/usr/bin/allinssl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
