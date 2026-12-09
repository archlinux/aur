# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>
# Contributor: liupold <rohn.ch@gmail.com>
# Contributor: parnmatt <matt@parnmatt.co.uk>
# Contributor: 2ion <dev@2ion.de>

_pkgname="cpdf"
pkgname="${_pkgname}-bin"
pkgver=2.9.4
pkgrel=1
pkgdesc="Coherent PDF commandline tool to manipulate PDF files"
arch=(
  'aarch64'
  'i686'
  'x86_64'
)
url="https://community.coherentpdf.com"
_url_bin="https://github.com/coherentgraphics/cpdf-binaries"
_url_src="https://github.com/johnwhitington/cpdf-source"
license=(
  'AGPL-3.0-or-later OR custom:Coherent PDF License'
)
depends=(
  'glibc'
)
provides=(
  "${_pkgname}"
)
conflicts=(
  "${_pkgname}"
)
_pkgsrc="${_pkgname}-${pkgver}"
source=(
  "${_pkgsrc}-CHANGELOG.md::${_url_bin}/raw/refs/tags/v${pkgver}/CHANGES.md"
  "${_pkgsrc}-LICENSE.md::${_url_bin}/raw/refs/tags/v${pkgver}/LICENSE.md"
  "${_pkgsrc}-MANUAL.pdf::${_url_bin}/raw/refs/tags/v${pkgver}/cpdfmanual.pdf"
  "${_pkgsrc}-README.md::${_url_bin}/raw/refs/tags/v${pkgver}/README.md"
  "${_pkgsrc}-man.1::${_url_src}/raw/refs/tags/v${pkgver}/${_pkgname}.1"
)
source_aarch64=(
  "${_pkgsrc}-aarch64::${_url_bin}/raw/refs/tags/v${pkgver}/Linux-ARM-64bit/${_pkgname}"
)
source_i686=(
  "${_pkgsrc}-i686::${_url_bin}/raw/refs/tags/v${pkgver}/Linux-Intel-32bit/${_pkgname}"
)
source_x86_64=(
  "${_pkgsrc}-x86_64::${_url_bin}/raw/refs/tags/v${pkgver}/Linux-Intel-64bit/${_pkgname}"
)
sha256sums=('8daa8da337cae8cba661d3a26989ea22c9603d9fed678b19cd6b168251648eea'
            '0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0'
            '8e5c7bc188a73ef32ce3479bed351dcd9ed1019e91f97324100fed5fe1db2518'
            '1cd113018c59e32b354f855185e26e798a6a4d563b7a568eed66467ff425d25c'
            'd70dbd138299dec0a90bc51f84ad3b6cfab8534c414f33b40d8620fc0ebb0e03')
sha256sums_aarch64=('58f4af4fe7fe702bc9320567460436c7dae949af9e862c8165bdd3a268de4f86')
sha256sums_i686=('471fc85987ef3692291757ce9a2d76f9b5028a73582baa9cf7d2b50cf1f99455')
sha256sums_x86_64=('c1e61bfa783f2ea4c16f753d09d7c9134693878e5792afa9a9500aeefb816a3b')

package() {
  cd "${srcdir}"
  install -vDm755 "${_pkgsrc}-${CARCH}"     "${pkgdir}/usr/bin/${_pkgname}"
  install -vDm644 "${_pkgsrc}-CHANGELOG.md" "${pkgdir}/usr/share/doc/${_pkgname}/CHANGELOG.md"
  install -vDm644 "${_pkgsrc}-LICENSE.md"   "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE.md"
  install -vDm644 "${_pkgsrc}-MANUAL.pdf"   "${pkgdir}/usr/share/doc/${_pkgname}/MANUAL.pdf"
  install -vDm644 "${_pkgsrc}-README.md"    "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -vDm644 "${_pkgsrc}-man.1"        "${pkgdir}/usr/share/man/man1/${_pkgname}.1"  
}
