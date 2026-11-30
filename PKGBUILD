# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=dip-bash
_gitname=kiipr
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Minimalist CLI clipboard manager designed for Linux"

pkgver=3.5.3
pkgrel=1
_gitversion=${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE"
		"${_appname}.service")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}")
sha256sums=('0afa4e6d931aad8bf35f44e011a86d4ffb718d3574608518f0a35b177220411d'
            '6d4f723073018e8894fea332efd42edc3f3a252787ce1d35b51fc839cdea65b0'
            '19d4e8a6994d6ad0c9da19ae4bb0f379ce348499ce578cdc27882de0ebc4965b')
sha256sums_x86_64=('8a721a3dfca358904b85e1146b8becbcc1fb46bac029ac2633daf658d483ee6f')
sha256sums_aarch64=('13671ffc98e7ee427a5e3de5cdb51afd6aea274261884e4f6d594e6ae482cc45')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "${_appname}.service" "${pkgdir}/usr/lib/systemd/user/${_appname}.service"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
