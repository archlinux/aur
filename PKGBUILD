# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=aisw-bin
pkgver=0.3.14
pkgrel=1
pkgdesc="Switch between multiple Claude Code, Codex and Gemini accounts"
arch=('x86_64' 'aarch64')
url="https://github.com/burakdede/aisw"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/burakdede/aisw/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/aisw-x86_64-unknown-linux-gnu")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/aisw-aarch64-unknown-linux-gnu")
sha256sums=('289c2b9adb07c4ccc42e2d9b6bba18d5f6099a87f0c25b2633262754eebc34d6')
sha256sums_x86_64=('fee888e1cdda9364248569d5055825c9f0f826d2f9654fc4dae1aa87a99d3a9b')
sha256sums_aarch64=('376782ff469501d763688ffceddef5692a81cc251fadc36b7f6c3266c43171e9')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/aisw"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
