# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=picogeeks
_gitname=blip
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A lightweight internet speed test utility (TUI & command), written in Rust."

pkgver=0.13.0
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
sha256sums=('d6e273e47701dc9b723ac6342dfa5c7043c4f88d48b7bfce309bbb8fd6f196c0'
            'd60cc87ec85db5b37ea208a77c2ceb617d04439af0d385466b68baedb3901b7e'
            '1af83de9d86d0c51a0db2443bf3b66cc3e8bb87f849b40b5ef019c37d53c24f6')
sha256sums_x86_64=('715c99a66491e9d3061bcaf0d00b4023c61aa84dd353b425f60ae10b3ce1e6ac')
sha256sums_aarch64=('c538b7f081331545b59d01635a4c7d8362fe52708a398006385a8e619cd9f2a0')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "MAN-${pkgver}.1" "${pkgdir}/usr/share/man/man1/${_appname}.1"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
