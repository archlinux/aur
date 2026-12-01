# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=visioncortex
_pkgname=vtracer
pkgname=${_pkgname}-bin
pkgver=1.0.0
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
            '8754a6819e3ee65948108711abe7e33b4abdc7cde24268de0e9c7039ec563562'
            '52cffea65e7d36fef7f2d07ab842b83b7947dc0f05e97a12b9a75321b5a4567d')
sha256sums_x86_64=('813381aa7daeb0423033145f8b8f95e730334fe3857bacdc338167e3af9cd4f8')
sha256sums_aarch64=('ad8b52cec2f4b8da7538988d7d0ebea96d31ba2eda7c31c9b900d0b33d560c5e')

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
