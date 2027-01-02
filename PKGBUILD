# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cydonia-bin
pkgver=0.2.23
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
sha256sums_x86_64=('672b66c5d022c76dabd1b7cf0508054d6b3b8c09b758b6c9acc553b22d213ae0')
sha256sums_aarch64=('12ab4b60be42bec0ea6e7da74756d931148ea7aae1e7f7c198e5e1e85c4ec82e')

package() {
  install -Dm755 "cydonia.app/bin/cydonia" "${pkgdir}/usr/bin/cydonia"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
