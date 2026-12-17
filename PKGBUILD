# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ymir-bin
pkgver=0.4.3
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
sha256sums_x86_64=('088573455b07a39b0526e1860e04d3488077798978ca8005d0f04eb7c78e9ef5')
sha256sums_aarch64=('3750b00f67e7477a120be56a3c1458d17363b53a26fef291873e2c9474c60033')

package() {
  install -Dm755 "ymir-sdl3" "${pkgdir}/usr/bin/ymir-sdl3"
  install -Dm644 "licenses/MaterialSymbols/LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
