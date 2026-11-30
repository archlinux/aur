# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=coven-bin
pkgver=0.5.2
pkgrel=1
pkgdesc="Local-first runtime and TUI for running Codex, Claude Code"
arch=('x86_64')
url="https://github.com/OpenCoven/coven"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/OpenCoven/coven/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/coven-v${pkgver}-linux-x64.tar.gz")
sha256sums=('8d7f1b6fc46dad4f5cb473e2fb4dc010a3236c731cb24f5f89bdfbab5c321a35')
sha256sums_x86_64=('9639342c6714d72cb84fc141069305dfe2c46f95a963bc380e22fd65769dab97')

package() {
  install -Dm755 "coven" "${pkgdir}/usr/bin/coven"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
