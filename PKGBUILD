# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=pivovarit
_gitname=tdocker
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A minimalistic terminal UI for everyday Docker operations"

pkgver=0.8.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux_amd64' 'linux_arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('docker')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}_${_barch[0]}")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}_${_barch[1]}")
sha256sums=('4db4a37eac34d5158715df3f767f72be2a1a790a5021b9430c044938db9041e2'
            'c99e2d2188bf75fa969cc9bc0d60e383785b0cc55d4dfc5ccf859ebe069f134e')
sha256sums_x86_64=('3002b23b39e9e79516ad70275a8723253bd647b6a8a598e35e527cad7677d9ec')
sha256sums_aarch64=('2ea5620b2f4f9a9c2a0cdcb5f8ce7f54c6df114dc45ff09dcc0c2a94850039d7')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
