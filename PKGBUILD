# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=python-drf-extensions
_name=drf_extensions
pkgver=0.8.0
pkgrel=1
pkgdesc="Extensions for Django REST Framework"
arch=('any')
url="https://github.com/chibisov/drf-extensions"
license=('MIT')
depends=('python' 'python-django' 'python-django-rest-framework' 'python-packaging')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/d/drf-extensions/$_name-$pkgver.tar.gz")
sha256sums=('c3f27bca74a2def53e8454a5c7b327595195df51e121743120b2f51ef5a52aaa')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_name-$pkgver"
  PYTHONPATH="$PWD" python -c '
import django
from django.conf import settings
settings.configure(INSTALLED_APPS=["rest_framework", "rest_framework_extensions"])
django.setup()
import rest_framework_extensions.mixins, rest_framework_extensions.routers, rest_framework_extensions.cache.decorators
'
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
