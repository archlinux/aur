# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=davidhfrankelcodes
_gitname=hubtui
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Browse Docker Hub from your terminal"

pkgver=0.5.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux_amd64' 'linux_arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Unlicense')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}_${_gitversion}_${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}_${_gitversion}_${_barch[1]}.tar.gz")
sha256sums=('912fd498fbffcf02bf2cda80e793b107df8c62a7291ec34ca568026d2e20b6fa')
sha256sums_x86_64=('69ad6675a3f9f31924ac3ebf2e706300c6f59ddf8a0d4a3b34b5bd08817d85e1')
sha256sums_aarch64=('0c2af152d9e57db81c36c0039fb01411565e6db3a40fb3f8613415a14acff189')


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

	install -Dm755 "${_gitname}_${_gitversion}_${_CARCH}/${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
