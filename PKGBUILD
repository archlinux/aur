# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dynacat-bin
pkgver=3.0.5
pkgrel=1
pkgdesc="Dashboard focused on dynamic reloading and easy integration with external applications"
arch=('x86_64' 'aarch64')
url="https://github.com/Panonim/dynacat"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Panonim/dynacat/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dynacat-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dynacat-linux-arm64.tar.gz")
sha256sums=('8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef')
sha256sums_x86_64=('889de71506ecd5db13924563d72b0ab79640d4055198bab3992ae9714df541e6')
sha256sums_aarch64=('eba30f19de9fbc7a6e3c944f70c38f93089bfd30277ceef3f3fae02d1ce1bfb4')

package() {
  install -Dm755 "dynacat" "${pkgdir}/usr/bin/dynacat"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
