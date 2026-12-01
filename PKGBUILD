# Maintainer:
# Contributor: Dennis Værum <archlinux@varum.dk>
# Contributor: qubeck <qubeck at disroot dot org>

pkgname=python-togglcli
_name=${pkgname#python-}
pkgver=4.0.1
pkgrel=1
pkgdesc="Command line tool and set of Python wrapper classes for interacting with toggl's API"
arch=(any)
url='https://toggl.uhlir.dev'
license=(MIT)
depends=(
  python
  python-click
  python-click-completion
  python-inquirer
  python-notify-py
  python-pbr
  python-pendulum
  python-prettytable
  python-requests
  python-validate-email
)
makedepends=(
  git
  python-build
  python-installer
  python-setuptools
  python-wheel
  twine
)
source=("${pkgname}::git+https://github.com/auhau/toggl-cli.git#tag=v${pkgver}")
sha256sums=('9d6c22c57892f98234fa4753f1fb07fa459c7fc4a7b7671770a132061672cfc5')

build() {
  cd "${pkgname}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${pkgname}"
  python -m installer --destdir="${pkgdir}" --prefix=/usr dist/*.whl
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
