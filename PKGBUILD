# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=herdr-auto-title-bin
pkgver=0.26.0
pkgrel=1
pkgdesc="Automatically name herdr tabs and panes from your current work"
arch=('x86_64' 'aarch64')
url="https://github.com/kryptamine/herdr-auto-title"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/kryptamine/herdr-auto-title/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/herdr-auto-title-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/herdr-auto-title-linux-arm64")
sha256sums=('6db43ac2a348403a4b2fdb31cb1ee4155f8d70aa08c5b34cc6c07b93d7d3f62b')
sha256sums_x86_64=('e7675a15544b37e6562ad6104ce4bfde7075ff4b7d93a54ff357624df9321843')
sha256sums_aarch64=('25f219ff1c5cdc35918816707e077b4ffc538b77acf0d0a6fbcc3e6da6e9aa43')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/herdr-auto-title"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
