# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=godotenv-bin
pkgver=1.5.1
pkgrel=1
pkgdesc="A Go port of Ruby's dotenv library (Loads environment variables from .env files)"
arch=('x86_64')
url="https://github.com/joho/godotenv"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/joho/godotenv/v${pkgver}/LICENCE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/godotenv-linux-amd64.tar.gz")
sha256sums=('4334bf49b7e1a6736ce1b21814d5cce392000204d059ee6a845eeb966e7a1e31')
sha256sums_x86_64=('720160816012b1b76acedad7cdc92a593c49d8ef4c425005e54f128923bcb35a')

package() {
  install -Dm755 "godotenv" "${pkgdir}/usr/bin/godotenv"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
