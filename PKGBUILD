# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=d4s-bin
pkgver=0.49.115
pkgrel=1
pkgdesc="Keyboard-driven TUI for Docker containers, Compose stacks and Swarm"
arch=('x86_64' 'aarch64')
url="https://github.com/jr-k/d4s"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/d4s_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/d4s_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('3bfaa87961f944904fa3a896d80f035e7cb8da8ab0d7623aaddf00d9fd0ee6fc')
sha256sums_aarch64=('aa6eb55c218f4f19fb1f8388cd5e6ae4289e3d5ab2532c120faaa18808d1c6f0')

package() {
  install -Dm755 "d4s" "${pkgdir}/usr/bin/d4s"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
