# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=Vladimir-csp
_pkgname=app2unit
pkgname=${_pkgname}
pkgver=1.5.3
pkgrel=1
pkgdesc="Utility to launch commands as systemd user units"

url="https://github.com/${_pkgauthor}/${_pkgname}"
license=('GPL-3.0-only')
arch=('any')

provides=("${_pkgname}" "${_pkgname}-open" "${_pkgname}-open-scope" "${_pkgname}-open-service" "${_pkgname}-term" "${_pkgname}-term-scope" "${_pkgname}-term-service")

makedepends=('make' 'scdoc')
depends=('sh' 'systemd' 'libnotify')

source=("${pkgname}-${pkgver}.tgz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('a6b994ec6f14ddaed12d9f23bc56ef9f5371c3e8ee4dd237bf7b2107bd83800d')

package() {
	cd "${srcdir}/${pkgname}-${pkgver}" || exit

	DESTDIR="${pkgdir}" prefix='/usr' make install

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
