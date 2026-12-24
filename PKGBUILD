# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=MarkVarga
_gitname=mango-editor
_appname=mg
pkgname=${_gitname}-bin
pkgdesc="Mango (mg) — a fast, LSP-powered terminal code editor"

pkgver=0.13.2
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
sha256sums_x86_64=('fffd79153f9a16025f6075b9b0926076f2b86fe3083cd6234222464456813a78')
sha256sums_aarch64=('afa4568a4976b6b95850b276f60f25c00983c4541e99f29bc44ad59e040e2c7d')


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
