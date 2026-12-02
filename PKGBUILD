# Maintainer: yar cohen <yardenack@gmail.com>
# Contributor: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Andrzej Giniewicz <gginiu@gmail.com>
# Contributor: Mariusz Szczepańczyk <mszczepanczyk@gmail.com>

gitname=jdcal
pkgname=python-$gitname-git
pkgver=1.4.1.26.gc82c3cf
pkgrel=1
pkgdesc="Julian dates, from proleptic Gregorian and Julian calendars"
arch=(any)
url=https://github.com/phn/$gitname
license=(BSD)
depends=(python)
makedepends=(
  git
  python-build
  python-installer
  python-setuptools
  python-wheel
)
checkdepends=(python-pytest)
provides=(python-jdcal)
conflicts=(python-jdcal)
source=("git+$url.git")
sha256sums=(SKIP)
pkgver() {
  cd "$srcdir/$gitname"
  git describe --long --tags | sed 's/^v//; s/-/./g'
}
build() {
  cd "$srcdir/$gitname"
  python -m build --wheel --no-isolation
}
check() {
  cd "$srcdir/$gitname"
  pytest -x
}
package() {
  cd "$srcdir/$gitname"
  python -m installer --destdir "$pkgdir" dist/*.whl
}
