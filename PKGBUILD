# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cydonia-bin
pkgver=0.2.17
pkgrel=1
pkgdesc="Control panel for Claude Code, Codex, OpenCode and other AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/crabtalk/cydonia"
license=('MIT')
depends=('glibc' 'libgcc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/crabtalk/cydonia/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/cydonia-linux-x86_64.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/cydonia-linux-aarch64.tar.xz")
sha256sums=('d7e627b4c0f82a7b4f23992446abbd7b84347b9d7abec321e01e26715d41ebf1')
sha256sums_x86_64=('55e89d23ddc6e0c78448a0ec85fb0726f10b5d2ab3a10b2a1d9e52151b42a809')
sha256sums_aarch64=('c0d2032146eae82f123528f5798192485a7c60e45812ed3e04a2ee04da25da67')

package() {
  install -Dm755 "cydonia.app/bin/cydonia" "${pkgdir}/usr/bin/cydonia"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
