# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tokenrouter-bin
pkgver=0.8.3
pkgrel=1
pkgdesc="tokenrouter is the next generation llm gateway"
arch=('x86_64' 'aarch64')
url="https://github.com/TokenFlux/TokenRouter"
license=('LGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tokenrouter_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tokenrouter_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('0994a5f92ba3ba8c6ddfed35b9e9dd0f22e65cda9714011fdb1c41a5fca28d0d')
sha256sums_aarch64=('c18e46d77690ea4ee3e5152865ec7cd587eeef96aec6c0ca51f505d5a2abea25')

package() {
  install -Dm755 "tokenrouter" "${pkgdir}/usr/bin/tokenrouter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
