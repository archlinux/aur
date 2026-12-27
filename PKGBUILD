# Maintainer: Radu Potop <radu@wooptoo.com>

pkgname=python-django-axes
_name=${pkgname#python-}
pkgver=9.1.1
pkgrel=1
pkgdesc='Keep track of failed login attempts in Django-powered sites'
arch=(any)
url="https://github.com/jazzband/django-axes"
license=("MIT")
depends=("python" "python-django")
makedepends=("python-build" "python-installer" "python-setuptools-scm")
source=("${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('67b30aede19b67d19bba46e500537c92c7f03da731dce3b5655220a32e406347')

build() {
    export SETUPTOOLS_SCM_PRETEND_VERSION_FOR_DJANGO_AXES="$pkgver"
    cd "$_name-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$_name-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
