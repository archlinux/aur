# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=noble-bin
pkgver=1.16.3
pkgrel=1
pkgdesc="A HUD terminal workspace with tabs and splits, git projects, system sensors and AI coding quota"
arch=('x86_64' 'aarch64')
url="https://github.com/MertSoylu/noble"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/noble-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/noble-linux-aarch64.tar.gz")
sha256sums_x86_64=('13e8f061f1cc45221b4f2ce5ea8fad405c2481a4b5e8b6ae544f2bd12e1f52ff')
sha256sums_aarch64=('b9f804d49088f9af68263a01b21a5e596417eafe5e868667013ddec3a9c07852')

package() {
  install -Dm755 "noble" "${pkgdir}/usr/bin/noble"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
