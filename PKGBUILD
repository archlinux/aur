# Maintainer: Radu Potop <radu at wooptoo dot com>

pkgname=python-django-ipware
_name=${pkgname#python-}
pkgver=9.0.1
pkgrel=1
pkgdesc='A Django application to retrieve clients IP address'
arch=(any)
url="https://github.com/un33k/$_name"
license=("MIT")
depends=("python" "python-django" "python-ipware")
makedepends=("python-build" "python-installer" "python-setuptools" "python-wheel")
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('1124afa4d46b00dec668c2d5a9685b05dee2ba6d6cfb3a6d41e55aa1c0d2cdc1')

build() {
    cd "$_name-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$_name-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
