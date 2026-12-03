# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=davidhfrankelcodes
_gitname=hubtui
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Browse Docker Hub from your terminal"

pkgver=0.4.0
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
sha256sums=('6c7ef88093c333ed63c5068435edfce417aab57edec5072f38a8cd6d3319e183')
sha256sums_x86_64=('3e13117271af1ecffed9e3e0714880815a0313c454979fda9bf7b12aabb25f00')
sha256sums_aarch64=('32fb0bdb32c62f06d653847752396fcea009372529cd8f40d2e709e9b7157890')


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
