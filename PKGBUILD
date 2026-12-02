# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ccx-rs-bin
pkgver=0.3.13
pkgrel=1
pkgdesc="Terminal AI coding assistant in the style of Claude Code, supporting Claude, OpenRouter and Ollama"
arch=('x86_64' 'aarch64')
url="https://github.com/anton-abyzov/ccx-rs"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'calculix' 'calculix-ccx')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/anton-abyzov/ccx-rs/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/ccx-linux-x64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/ccx-linux-arm64")
sha256sums=('1c47a6ad317947f649a0e749d4b75fd351bc734f77d96e8e83c33c171f090303')
sha256sums_x86_64=('e246c5462884415bd40701af6d92ae387822572debfdc65a95aace4a57de75cb')
sha256sums_aarch64=('9520e4e7c3eee5f85b6cc1f2f1b6e59dee4926b8e0a240d79d23cd51b2a857ca')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/ccx"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
