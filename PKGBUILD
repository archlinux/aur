# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=swarmcli-bin
pkgver=2.6.0
pkgrel=1
pkgdesc="A terminal UI for Docker Swarm that makes cluster state easier to see, understand, and reason about"
arch=('x86_64' 'aarch64')
url="https://github.com/eldara-tech/swarmcli"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/swarmcli_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/swarmcli_Linux_arm64.tar.gz")
sha256sums_x86_64=('5dd643a0c6e12a4d5691cbe577fb09d5a01616493a6cf447422140f94ff55bff')
sha256sums_aarch64=('990bb48f10fe46b5751d55e9f49a911dec672dc812097a2453fedd61278cce75')

package() {
  install -Dm755 "swarmcli" "${pkgdir}/usr/bin/swarmcli"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
