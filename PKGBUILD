# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: Ryan Delaney <ryan.patrick.delaney at proton dot me>
# Contributor: Luis Martinez <luis at martinez at disroot dot org>
# Contributor: Caltlgin Stsodaat <contact@fossdaily.xyz>

_gitauthor=kellyjonbrazil
_gitname=jello
_appname=${_gitname}
pkgname=${_appname}
pkgdesc="CLI tool to filter JSON and JSON Lines data with Python syntax. (Similar to jq)"

pkgver=2.1.0
pkgrel=1
_gitversion=v${pkgver}

arch=('any')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")

makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
depends=('python' 'python-pygments')

options=('!strip')

source=("${pkgname}-${pkgver}.tgz::${_ghurl}/archive/${_gitversion}.tar.gz")
sha256sums=('7ec84455c455a6a2b602fffff15b841be77c8a76a328bcc7b1d72f421641b60a')


prepare() {
	cd "${pkgname}-${pkgver}"

	## setup.py installs man page to site-package directory; we don't want that
	sed -i '/include_package_data/s/True/False/' setup.py
}

build() {
	cd "${pkgname}-${pkgver}"

	python -m build --wheel --no-isolation
}

check() {
	cd "${pkgname}-${pkgver}"

	python -m unittest
}

package() {
	cd "${pkgname}-${pkgver}"

	python -m installer --destdir="${pkgdir}/" dist/*.whl

	install -Dvm644 "man/${_appname}.1" -t "${pkgdir}/usr/share/man/man1/"

	local _site="$(python -c 'import site; print(site.getsitepackages()[0])')"
	install -dv "${pkgdir}/usr/share/licenses/${pkgname}/"
	ln -sv "${_site}/${pkgname}-${pkgver}.dist-info/licenses/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/"

	install -Dvm644 "README.md" "ADVANCED_USAGE.md" -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
