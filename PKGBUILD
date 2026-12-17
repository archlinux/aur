# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=ffimnsr
_gitname=ee
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A quick simple editor for your needs. Aims to be smooth like butter when opening large files."

pkgver=0.11.21
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')
_barch=('x86_64-unknown-linux-musl')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${_barch[0]}.tar.gz"
			   "${_appname}-language-pack-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-language-pack-${pkgver}-${_barch[0]}.tar.gz")
sha256sums_x86_64=('f2860cb8f2bfdd81c50f55926656c164ccd0886b1463b142bb57a769ad7e1025'
                   '8f8d39cc3a2c39a13d89a0f4ce005b7301ccc2a8b984592ae9dd060986321709')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;
esac

prepare() {
	cd "${srcdir}/" || exit

	rsync -a --remove-source-files grammars ${_appname}-${pkgver}-${_CARCH}/share/${_appname}/ && rmdir grammars
}

build() {
	cd "${srcdir}/${_appname}-${pkgver}-${_CARCH}/" || exit

	./${_appname} completions bash > ${_appname}.bash
	./${_appname} completions zsh > ${_appname}.zsh
	./${_appname} completions fish > ${_appname}.fish
}

package() {
	cd "${srcdir}/${_appname}-${pkgver}-${_CARCH}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -dm755 "${pkgdir}/usr/share" && cp -rf "share/${_appname}" "${pkgdir}/usr/share/"

	install -Dm644 "${_appname}.bash" "${pkgdir}/usr/share/bash-completion/completions/${_appname}"
	install -Dm644 "${_appname}.zsh" "${pkgdir}/usr/share/zsh/site-functions/_${_appname}"
	install -Dm644 "${_appname}.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/${_appname}.fish"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
