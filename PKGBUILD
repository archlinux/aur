# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=SUPERCILEX
_gitname=forkfs
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="ForkFS allows you to sandbox a process's changes to your file system"

pkgver=0.2.8
pkgrel=1
_gitversion=${pkgver}

arch=('x86_64' 'aarch64')
_barch=("${arch[0]}-unknown-linux-gnu" "${arch[1]}-unknown-linux-gnu")

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc')

install="${_appname}.install"

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}")
sha256sums=('7e8e7c711e475476d2c115ce913c562a3ab9956fa7281a630fbd078600ea7857'
            'cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('04568352e698c85d67cad0f43733a874a4e7e164a4554b1e3731afc4de1e90f4')
sha256sums_aarch64=('5c32062d4e9dea7f35698e87366f0eb72f2b4069aca2a0d56abcd91119d677b2')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
