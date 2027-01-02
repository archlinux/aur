# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sortie-bin
pkgver=1.34.0
pkgrel=1
pkgdesc="Turn tracker tickets into autonomous agent sessions"
arch=('x86_64' 'aarch64')
url="https://github.com/sortie-ai/sortie"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/sortie_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/sortie_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('501e515a6854399dc495b62e259f0aeb98d3eea0ccc1d2052d21b303b47ceda5')
sha256sums_aarch64=('7705f37badc7b0eab36ff8ef1bc76dc047ec1428a08e1e7c17234ea3e70818f4')

package() {
  install -Dm755 "sortie" "${pkgdir}/usr/bin/sortie"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
