# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=allinssl-bin
pkgver=1.1.6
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
sha256sums_x86_64=('6c07f8a871def7c2b62283e2c1a929aae9a7d651e30d8cea60bfa6c4ede60736')
sha256sums_aarch64=('e2c71a249c49a1e84fea7617351239c8b41378ce41f2a9950723ea1383e317cd')

package() {
  install -Dm755 "allinssl" "${pkgdir}/usr/bin/allinssl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
