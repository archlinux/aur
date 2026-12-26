# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=picogeeks
_gitname=blip
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A lightweight internet speed test utility (TUI & command), written in Rust."

pkgver=0.11.1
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

source=("MAN-${pkgver}.1::${_ghurlraw}/man/${_appname}.1"
		"README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}")
sha256sums=('da267e3425533be90fb23ba2f33f8ae48b52a2a13f61839beeb1453fc113b3d0'
            '6ad0dc2124c1c13929f69c8517433136025223442f3f26d3e3190e4ab3c4d845'
            '1af83de9d86d0c51a0db2443bf3b66cc3e8bb87f849b40b5ef019c37d53c24f6')
sha256sums_x86_64=('2ebe259c1d0782bf50b2680189e20bef78baa3354cc61ce2d11537f62c52a977')
sha256sums_aarch64=('7ad75d99f8b1cba79431668035c6686322b499f71140934bcd5e0c7d3ef87c38')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "MAN-${pkgver}.1" "${pkgdir}/usr/share/man/man1/${_appname}.1"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
