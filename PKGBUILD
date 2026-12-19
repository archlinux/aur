# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=picogeeks
_gitname=blip
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A lightweight internet speed test utility (TUI & command), written in Rust."

pkgver=0.7.4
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
sha256sums=('58f7f68042a62df6b49a1c23d40ae47f4c37cf2f0a94baadad996e0350a8363a'
            '497b9c308d4f2a1ed0cd59388a45673522a9d9aecc63e72d51c4595bd942907c'
            '1af83de9d86d0c51a0db2443bf3b66cc3e8bb87f849b40b5ef019c37d53c24f6')
sha256sums_x86_64=('fb990a56a2271ae8980b87364102565b23cdeb28719ddf902405425b9a97d9f4')
sha256sums_aarch64=('61f2a67d1df9f41689474be325473dd3ae9bfead3a6d3f2ecb31a0c0036cc77a')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "MAN-${pkgver}.1" "${pkgdir}/usr/share/man/man1/${_appname}.1"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
