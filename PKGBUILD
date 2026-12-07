# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=coursier
_pkgname=coursier
pkgname=${_pkgname}-bin
pkgver=2.1.27
pkgrel=1
pkgdesc='Pure Scala Artifact Fetching'
arch=('x86_64' 'aarch64')
url="https://github.com/${_pkgauthor}/${_pkgname}"
_urlraw="https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/v${pkgver}"
license=('Apache-2.0')

replaces=('coursier-native-bin')
provides=("${_pkgname}" "cs")
conflicts=("${_pkgname}")
depends=('glibc' 'zlib')

source=("LICENSE-${pkgver}::${_urlraw}/LICENSE"
        "README-${pkgver}.md::${_urlraw}/README.md")
source_x86_64=("coursier-${arch[0]}-${pkgver}.gz::${url}/releases/download/v${pkgver}/cs-${arch[0]}-pc-linux.gz")
source_aarch64=("coursier-${arch[1]}-${pkgver}.gz::${url}/releases/download/v${pkgver}/cs-${arch[1]}-pc-linux.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30'
            '0652aa3cddf379c759a5a4119522ed531e909246d8a950b026bd24211a1cac0e')
sha256sums_x86_64=('9bf62b300a043260f39bc738ddb90dd02a1d2cc998931251614e1749d3231e07')
sha256sums_aarch64=('dc85935416e54047233a9ffa449636b02673c5d8bbb6468e949f2f4350f80df1')


package() {
    cd "${srcdir}/" || exit

    install -Dm755 "${_pkgname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${provides[0]}"
    ln -rsf "${pkgdir}/usr/bin/${provides[0]}" "${pkgdir}/usr/bin/${provides[1]}"

    install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
