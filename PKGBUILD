# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=visioncortex
_pkgname=vtracer
pkgname=${_pkgname}-bin
pkgver=1.1.0
pkgrel=1
pkgdesc='Raster to Vector Graphics Converter'
url="https://github.com/${_pkgauthor}/${_pkgname}"
_urlraw="https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/${pkgver}"
arch=('x86_64' 'aarch64')
license=('MIT')
depends=('glibc')
makedepends=('help2man')
conflicts=("${_pkgname}")
provides=("${_pkgname}")
source=("LICENSE-${pkgver}::${_urlraw}/LICENSE"
        "README-${pkgver}.md::${_urlraw}/README.md"
        "CHANGELOG-${pkgver}.md::${_urlraw}/CHANGELOG.md")
source_x86_64=("${url}/releases/download/${pkgver}/${_pkgname}-${arch[0]}-unknown-linux-musl.tar.gz")
source_aarch64=("${url}/releases/download/${pkgver}/${_pkgname}-${arch[1]}-unknown-linux-musl.tar.gz")
sha256sums=('81ee739f355765c110fc89feff14ffffce829901f96ba811fd0b65a41a8636c7'
            '9d6640bb6b4f2fe2eee2296974b78c60e2e0abd93b4c0f170d2d31620f1761a2'
            '27c39c5d06189307880bd10ee44904615f88929611598228c103cfef78ca62ee')
sha256sums_x86_64=('e1551c28b94a617b865b9cacb2c155e8ef6015c5298b1754cf8762feff13d6d5')
sha256sums_aarch64=('61dba54d2c775cce97034a57e5aa7c26f7f97f1f2f186d1623e89f1bbe996782')

build() {
  cd "${srcdir}/" || exit

  help2man ./${_pkgname} --output "MAN-${pkgver}.1" --no-info
}

package() {
  cd "${srcdir}/" || exit

  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

  install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

  install -Dm644 "MAN-${pkgver}.1" "${pkgdir}/usr/share/man/man1/${_pkgname}.1"
  gzip "${pkgdir}/usr/share/man/man1/${_pkgname}.1"
}
