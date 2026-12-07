# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cmdshape-bin
pkgver=0.9.6
pkgrel=1
pkgdesc="Filter noisy command output for coding agents with deterministic rules"
arch=('x86_64' 'aarch64')
url="https://github.com/suppierk/cmdshape"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/suppierk/cmdshape/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/cmdshape_${pkgver}_linux_amd64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/cmdshape_${pkgver}_linux_arm64.zip")
sha256sums=('bb80ba2fa41f64905dce45936458857fa02d96910d38c49f862c0cbb73a2fef1')
sha256sums_x86_64=('0b99b41f1b171953d3350b87a54c384284e0dcf7f13b657cba3652de343d9d29')
sha256sums_aarch64=('369c6fa7844de0a46e51326bc7b99eb418c0f6c0f031e6230ef2ee6281945c38')

package() {
  install -Dm755 "cmdshape" "${pkgdir}/usr/bin/cmdshape"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
