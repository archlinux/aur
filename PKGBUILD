# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=vivy-company
_gitname=numby
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A powerful natural language calculator with both CLI and TUI"

pkgver=0.1.9
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc')

options=('!strip')

source=("CONVERSIONS-${pkgver}.numby::${_ghurlraw}/examples/conversions.numby"
		"ARITHMETIC-${pkgver}.numby::${_ghurlraw}/examples/arithmetic.numby"
		"COMPLEX-${pkgver}.numby::${_ghurlraw}/examples/complex.numby"
		"BASIC-${pkgver}.numby::${_ghurlraw}/examples/basic.numby"
		"README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[1]}.tar.gz")
sha256sums=('b34797fd53b8a2b0e015a3ada9b69d833b948017e12780bf76a8bb6e3c87d7a6'
            'c628efc4abe16c3e0234a0007380a21cd11b251c6f2c593a5415a2afd9578db3'
            '2f218cf5e5f01b3e9704a7a0310005052c64b75f6da3e41ad7169934e32da065'
            '03e4ef582c84ee5606b55a068c57d86289acc707bc51f954728d19a5a4a05d9f'
            '43482e09d64d62bfe9027303aa03282d095cee4720b87b2622a6d96ca37dcfb1'
            '2bb87f0f7c3423e2abf0801befe25dfa63d1b0dded36324da82c95e75d302317')
sha256sums_x86_64=('82343ccd49447ecd04d593b660a0249bc1e099994d33fbf9e01179b9e7b7c731')
sha256sums_aarch64=('ebd782260cd49c094b92eac49f3b2fb52d2565367a8828bc54f3ce807e32334c')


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

	install -Dm755 "${_gitname}-${_gitversion}-${_CARCH}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "CONVERSIONS-${pkgver}.numby" "${pkgdir}/usr/share/doc/${pkgname}/examples/conversions.numby"
	install -Dm644 "ARITHMETIC-${pkgver}.numby" "${pkgdir}/usr/share/doc/${pkgname}/examples/arithmetic.numby"
	install -Dm644 "COMPLEX-${pkgver}.numby" "${pkgdir}/usr/share/doc/${pkgname}/examples/complex.numby"
	install -Dm644 "BASIC-${pkgver}.numby" "${pkgdir}/usr/share/doc/${pkgname}/examples/basic.numby"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
