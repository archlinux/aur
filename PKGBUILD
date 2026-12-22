# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=file.d-bin
pkgver=0.91.0
pkgrel=1
pkgdesc="Fast tool for building data pipelines that read, process and output events"
arch=('x86_64' 'aarch64')
url="https://github.com/ozontech/file.d"
license=('BSD-3-Clause')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/file.d_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/file.d_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('75767e3333bfb7a598456ecde8ea4610f12d9fbcb12c30694898e2274cfb2b77')
sha256sums_aarch64=('693546b83039b94f5518f69aa2ad23e47b907ce7c02560ae61f4aec83614ef83')

package() {
  install -Dm755 "file.d" "${pkgdir}/usr/bin/file.d"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
