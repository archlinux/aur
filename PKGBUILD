# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=Division-36
_gitname=Z-Jail
_appname=${_gitname,,}
_execname=${_appname//-/_}
pkgname=${_appname}
pkgdesc="A lightweight, multi-layer Linux sandbox for secure, auditable code execution"

pkgver=1.2.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('LicenseRef-AXIOM')

makedepends=('make' 'nasm')
depends=('bash')

provides=("${_execname}")

options=('!strip')

source=("git+${url}.git#tag=${_gitversion}")
sha256sums=('72a4b1d89da487b12af2eb7b20e2220af9304b2ac50cea2524191904033dd992')


build() {
	cd "${srcdir}/${_gitname}/" || exit 1

	env -u CFLAGS make
}

check() {
	cd "${srcdir}/${_gitname}/" || exit 1

	env -u CFLAGS make check

	env -u CFLAGS make test
}

package() {
	cd "${srcdir}/${_gitname}/" || exit 1

	make install DESTDIR="${pkgdir}" PREFIX="/usr"

	install -Dm644 "completions/${_execname}.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/${_execname}.fish"
	install -Dm644 "completions/${_execname}.bash" "${pkgdir}/usr/share/bash-completion/completions/${_execname}"
	install -Dm644 "completions/${_execname}.zsh" "${pkgdir}/usr/share/zsh/site-functions/_${_execname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
