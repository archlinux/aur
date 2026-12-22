# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=l1a
_gitname=dog
_appname=${_gitname}
pkgname=${_appname}dns-bin
pkgdesc="Command-line DNS client with colourful output, DoT, DoH and JSON"

pkgver=0.10.2
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('GPL-3.0-or-later')

provides=("${_appname}")
conflicts=("${pkgname%-bin}" "${_appname}")

depends=()

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[1]}.tar.gz")
sha256sums_x86_64=('22cca13327920d851dce8497c99cdd9e5c46878a1f520b2682820acde4a4632e')
sha256sums_aarch64=('075af0ad522157164edc28f8380163152b66c1923058fabb2f2f48cd7706c9e8')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;
esac

prepare() {
	cd "${srcdir}/${_gitname}-${_gitversion}-${_CARCH}/" || exit

	rm "completions/${_appname}.elv"
	rm "completions/_${_appname}.ps1"
	mv "completions/_${_appname}" "completions/${_appname}.zsh"
	mv "completions/${_appname}.nu" "completions/${_appname}.nushell"
}

package() {
	cd "${srcdir}/${_gitname}-${_gitversion}-${_CARCH}/" || exit

	install -Dm755 "bin/${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "man/${_appname}.1" "${pkgdir}/usr/share/man/man1/${_appname}.1"

	install -Dm644 "completions/${_appname}.zsh" "${pkgdir}/usr/share/zsh/site-functions/_${_appname}"
	install -Dm644 "completions/${_appname}.bash" "${pkgdir}/usr/share/bash-completion/completions/${_appname}"
	install -Dm644 "completions/${_appname}.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/${_appname}.fish"
	install -Dm644 "completions/${_appname}.nushell" "${pkgdir}/usr/share/nushell/vendor/autoload/${_appname}-completions.nu"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
