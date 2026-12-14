# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ymir-bin
pkgver=0.4.2
pkgrel=1
pkgdesc="Sega Saturn emulator"
arch=('x86_64' 'aarch64')
url="https://github.com/ymir-emu/Ymir"
license=('GPL-3.0-only')
depends=('glibc' 'libgcc' 'libstdc++' 'vulkan-icd-loader')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/ymir-linux-x86_64-AVX2-v${pkgver}.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/ymir-linux-AArch64-NEON-v${pkgver}.tar.xz")
sha256sums_x86_64=('dbc784238b27a880e4838ab21f0a648a8f965a2fa7c543f4f4811376523c5589')
sha256sums_aarch64=('3b096937af8b0369be77bd20a2254ee08d0d8faf80cbb0aab1c252ca40c09231')

package() {
  install -Dm755 "ymir-sdl3" "${pkgdir}/usr/bin/ymir-sdl3"
  install -Dm644 "licenses/MaterialSymbols/LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
