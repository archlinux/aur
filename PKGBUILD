# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cloudemu-bin
pkgver=2.16.0
pkgrel=1
pkgdesc="Local cloud provider simulator"
arch=('x86_64' 'aarch64')
url="https://github.com/stackshy/cloudemu"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cloudemu_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cloudemu_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('14287b52bbda515283cd19cefb1939d2de5d7e19fe4e5d76d30c198a3c00d343')
sha256sums_aarch64=('c6dcec602d6f13562064e5478edc83829b7594fde9ad44dd9a973e315cb9fe81')

package() {
  install -Dm755 "cloudemu" "${pkgdir}/usr/bin/cloudemu"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
