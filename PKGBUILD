# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gophenberg-bin
pkgver=0.21.0
pkgrel=1
pkgdesc="Plugin-first CMS with a Gutenberg editor"
arch=('x86_64' 'aarch64')
url="https://github.com/gopherium/gophenberg"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gophenberg_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gophenberg_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('a3315d5255713c20a636383592fc962cd21284ba34186bab9dfc9af85b3366b2')
sha256sums_aarch64=('214288d415cfa7dc822d703685524b1c8c37a534e9f4ac45f9c2857b25998c2b')

package() {
  install -Dm755 "gophenberg" "${pkgdir}/usr/bin/gophenberg"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
