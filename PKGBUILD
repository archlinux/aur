# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wp2hugo-bin
pkgver=1.41.0
pkgrel=1
pkgdesc="Migrate WordPress sites to Hugo"
arch=('x86_64' 'aarch64')
url="https://github.com/ashishb/wp2hugo"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/wp2hugo_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/wp2hugo_Linux_arm64.tar.gz")
sha256sums_x86_64=('5dc8aa21b774eef75711a21222aa0a68387b85e671c01e42fce6ee7595534464')
sha256sums_aarch64=('25e39c4c682a2dbe6b255341c629b351a1cf7faebd8a94c94e16dd421df6512f')

package() {
  install -Dm755 "wp2hugo" "${pkgdir}/usr/bin/wp2hugo"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
