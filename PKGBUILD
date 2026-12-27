# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=Slyverr
_gitname=langmeld
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A Rust-first framework for building programming languages and DSLs with declarative definitions, extensible behavior, and automatically generated tooling"

pkgver=0.9.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')
_barch=('x86_64-unknown-linux-gnu')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0' 'MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[0]}.tar.gz")
sha256sums_x86_64=('644fe042154f3fb75a25befcb57319270b86f34cbd6ff4d1fbcbb14dcd9640eb')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;
esac

package() {
	cd "${srcdir}/${_gitname}-${_gitversion}-${_CARCH}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 LICENSE-* -t "${pkgdir}/usr/share/licenses/${pkgname}/"

	install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
