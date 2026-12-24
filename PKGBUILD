# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=l1a
_gitname=tach
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Pure-Rust terminal system monitor with braille wave graphs and glow bars"

pkgver=0.3.18
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('GPL-3.0-or-later')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=()

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[1]}.tar.gz")
sha256sums_x86_64=('c6ceeb566eaad99ce460bd080155b7321c5f67d8b71c0d5b55288d26f6e02c46')
sha256sums_aarch64=('ef8f4ad3ff001e1733525382c700c36e20ac1ae5b55e4470fa9722bcef139439')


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
