# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gee-bin
pkgver=1.1.3
pkgrel=1
pkgdesc="Copy stdin to several files and stdout, like tee with extra options"
arch=('x86_64' 'aarch64')
url="https://github.com/hahwul/gee"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gee_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gee_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('8c3bbce661bd413b5faf3673164591e1fb50352b9275e9dcf4b30ca89e6c2b94')
sha256sums_aarch64=('97766f01c0afeb5b43775e6b764f28e62a0e999476bf22841e2b992f2900bf44')

package() {
  install -Dm755 "gee" "${pkgdir}/usr/bin/gee"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
