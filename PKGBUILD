# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=Vladimir-csp
_pkgname=app2unit
pkgname=${_pkgname}
pkgver=1.5.2
pkgrel=1
pkgdesc="Utility to launch commands as systemd user units"

url="https://github.com/${_pkgauthor}/${_pkgname}"
license=('GPL-3.0-only')
arch=('any')

provides=("${_pkgname}" "${_pkgname}-open" "${_pkgname}-open-scope" "${_pkgname}-open-service" "${_pkgname}-term" "${_pkgname}-term-scope" "${_pkgname}-term-service")

makedepends=('make' 'scdoc')
depends=('sh' 'systemd' 'libnotify')

source=("${pkgname}-${pkgver}.tgz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('e5135642a97647b1371799f0333bd3c8e284192529d69274ba16d59a53ac179d')

package() {
	cd "${srcdir}/${pkgname}-${pkgver}" || exit

	DESTDIR="${pkgdir}" prefix='/usr' make install

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
