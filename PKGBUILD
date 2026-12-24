# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=file.d-bin
pkgver=0.93.0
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
sha256sums_x86_64=('db3f54cb973f2bf040e6219acb97ddbd9501f9d6cfe729d260a1a61cddc1ca2a')
sha256sums_aarch64=('96adbf71eac9cdd275631244a3ffa03755f1452dbd6f9a4f68f03969d05ae641')

package() {
  install -Dm755 "file.d" "${pkgdir}/usr/bin/file.d"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
