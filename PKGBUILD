# Maintainer: Kemel Zaidan <kemelzaidan at gmail dot com> 
# Contributor: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgname=syswatch
pkgname=${_pkgname}-bin
pkgdesc="Single-host system diagnostics TUI"
pkgver=0.14.6
pkgrel=1
arch=('x86_64' 'aarch64')
_barch=('linux-x86_64-static' 'linux-aarch64-static')
_ghurlraw="https://raw.githubusercontent.com/matthart1983/${_pkgname}/refs/tags/v${pkgver}"
url="https://github.com/matthart1983/${_pkgname}"
license=('MIT')
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-git")
options=('!strip' '!debug')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
	"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")

source_x86_64=("${_pkgname}-${arch[0]}-${pkgver}.tgz::${url}/releases/download/v${pkgver}/${_pkgname}-${_barch[0]}.tar.gz")

source_aarch64=("${_pkgname}-${arch[1]}-${pkgver}.tgz::${url}/releases/download/v${pkgver}/${_pkgname}-${_barch[1]}.tar.gz")

sha256sums=('bb31263561365f7db9e7d13935990a7793fd4b4ec759950c0ef5101d9a57414c'
            'e78d969849862ac5abf431de8929c62759311a0cc58fd404eaf30996ab3f9162')
sha256sums_x86_64=('4fd304addaadf2c273e7053cb4e0bdee1c686d0d353247ef5fd7dc71c6b2ef76')
sha256sums_aarch64=('8ce2489cb1a400d723432c892491b28313c90e75a3ec0e6e671b1b78f8270bfe')


case ${CARCH} in
  ${arch[0]})
    _CARCH=${_barch[0]}
    ;;

  ${arch[1]})
    _CARCH=${_barch[1]}
    ;;
esac

package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_pkgname}-${_CARCH}" "${pkgdir}/usr/bin/${_pkgname}"
	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
