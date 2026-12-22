# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=l1a
_gitname=tach
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Pure-Rust terminal system monitor with braille wave graphs and glow bars"

pkgver=0.3.16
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
sha256sums_x86_64=('00dee6236b44dfafa92f64c3a2d8715826689df39742d3e7e600991fef335e63')
sha256sums_aarch64=('19e90eef20524c51e0e7a282018382b71a4e6b7b4c23e7b3e28fec3e8a50f38d')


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
