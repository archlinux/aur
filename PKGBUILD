# Maintainer: Zoe Wetzel <aur@commanderred.xyz>
# Contributor: Zoe Wetzel <aur@commanderred.xyz>
# Contributor: Denis 'GNUtoo' Carikli <GNUtoo@cyberdimension.org>

_pkgname=bundlewrap
pkgname=python-${_pkgname}
pkgver=5.3.0
pkgrel=1
pkgdesc="Config management with Python"
arch=('any')
url='https://bundlewrap.org'
license=('GPL-3.0-only')
depends=(
  'python'
  'python-bcrypt'
  'python-cryptography'
  'python-jinja'
  'python-librouteros>=3.0.0'
  'python-mako'
  'python-packaging>=25'
  'python-yaml'
  'python-requests>=1.0.0'
  'python-tomlkit'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
checkdepends=('python-pytest')
options=(!emptydirs)
source=("https://github.com/bundlewrap/${_pkgname}/archive/refs/tags/${pkgver}.tar.gz")
sha512sums=('61ce870141dc42ad7499b330b118da844b02896cc84dc51d20ea8ade9488853efcb7e2271e4c05257a94b50b9ba8c05a3fbb9f88af23fd46b0d9b8911d962468')

build() {
  cd "${_pkgname}-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${_pkgname}-${pkgver}"
  python -m pytest tests/unit
}

package() {
  cd "${_pkgname}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
