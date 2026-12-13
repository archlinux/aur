# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dopbase-bin
pkgver=0.2.4
pkgrel=1
pkgdesc="Lightweight self-hosted secrets manager in a single file"
arch=('x86_64' 'aarch64')
url="https://github.com/dopbase/dopbase"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dopbase_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dopbase_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('536e44054b52d44436dd305c3479f753f1ffa7a71dde1e1ef910b61d01fe921a')
sha256sums_aarch64=('399a67f6f462a2d5937ea9a34ae91906318f62763be6c1efa525df81190af065')

package() {
  install -Dm755 "dopbase" "${pkgdir}/usr/bin/dopbase"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
