# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=aisw-bin
pkgver=0.3.12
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
sha256sums_x86_64=('2e987a925fbd8f3889c965d44a73bb6d02e5f3ad96df3959c737905f1d1a9a50')
sha256sums_aarch64=('8eb97ea5bd3c19fe31370693b7f66de5a914517357526f586289c35b134e2e74')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/aisw"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
