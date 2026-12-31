# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=MarkVarga
_gitname=mango-editor
_appname=mg
pkgname=${_gitname}-bin
pkgdesc="Mango (mg) — a fast, LSP-powered terminal code editor"

pkgver=0.14.3
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-amd64' 'linux-arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source_x86_64=("${pkgname%-bin}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname%-editor}-${_gitversion}-${_barch[0]}.tar.gz")
source_aarch64=("${pkgname%-bin}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname%-editor}-${_gitversion}-${_barch[1]}.tar.gz")
sha256sums_x86_64=('8756cbc5ddef44d01188a68aaef6f9e25b21ef27c811c73a77da9d5aae734247')
sha256sums_aarch64=('b5775224022cdbd6002724f0828482b2ab20a91502663130dd9af4be0ef7d7bd')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;
esac

package() {
	cd "${srcdir}/${_gitname%-editor}-${_gitversion}-${_CARCH}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
