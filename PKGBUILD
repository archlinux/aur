# Maintainer: Martin Rys <https://rys.rs/contact>

pkgname=bookstack
pkgver=26.12.1
pkgrel=1
pkgdesc='A simple, self-hosted, easy-to-use platform for organising and storing information'
arch=('any')
url="https://codeberg.org/bookstack/bookstack"
license=('MIT')
# https://www.bookstackapp.com/docs/admin/installation/
depends=(
	'php'
	'php-gd'
)
optdepends=(
	'php-apache: webserver and a PHP implementation'
	'php-fpm: fastCGI'
	'mariadb: database'
	'nginx: webserver'
)
makedepends=('composer')
source=(
	"${pkgname}-${pkgver}.tar.gz::https://codeberg.org/bookstack/bookstack/archive/v${pkgver}.tar.gz"
	'bookstack.conf'
)
sha256sums=('bf22f2139f921df938308430dac448d42a3d4abe648f0e255c960f3eb12dbc29'
            '82152fc91366d1bd623c559c03240f070e08d45a084a4c6e2e211f671bee8c78')
options=('!strip')
backup=("etc/webapps/${pkgname}/config.env")

package() {
	cd "${srcdir}/${pkgname}"
	COMPOSER_ALLOW_SUPERUSER=1 composer install --no-dev --ignore-platform-reqs --no-interaction

	install -d \
		"${pkgdir}/etc/webapps/${pkgname}" \
		"${pkgdir}/usr/share/webapps/${pkgname}" \
		"${pkgdir}/usr/share/licenses/${pkgname}" \
		"${pkgdir}/var/lib" \
		"${pkgdir}/var/cache/${pkgname}"
	cp -r * "${pkgdir}/usr/share/webapps/${pkgname}"
	install -D "${srcdir}/${pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}"

	install -Dm644 .env.example "${pkgdir}/etc/webapps/${pkgname}/config.env"

	ln -s "/etc/webapps/${pkgname}/config.env" "${pkgdir}/usr/share/webapps/${pkgname}/.env"
	rm -rf "${pkgdir}/usr/share/webapps/${pkgname}/bootstrap/cache"

	ln -s "/var/cache/${pkgname}" "${pkgdir}/usr/share/webapps/${pkgname}/bootstrap/cache"

	mv "${pkgdir}/usr/share/webapps/${pkgname}/storage" "${pkgdir}/var/lib/${pkgname}"
	ln -s "/var/lib/${pkgname}" "${pkgdir}/usr/share/webapps/${pkgname}/storage"

	install -Dm644 "${srcdir}/bookstack.conf" "${pkgdir}/usr/lib/tmpfiles.d/bookstack.conf"
}
