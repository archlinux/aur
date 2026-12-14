# Maintainer: Ben Copeland <ben@copeland.me.uk>
# Contributor: Roshless <pkg@roshless.com>
# Contributor: Jeremy Audet

pkgname=python-django-tables2
_name=django_tables2
pkgver=3.0.1
pkgrel=1
pkgdesc="Table/data-grid framework for Django"
arch=('any')
url="https://github.com/jieter/django-tables2"
license=('BSD-2-Clause')
depends=('python' 'python-django')
makedepends=('python-build' 'python-installer' 'python-hatchling')
checkdepends=('python-lxml' 'python-pytz' 'python-openpyxl' 'python-psycopg2' 'python-django-filter' 'python-yaml')
optdepends=('python-tablib: export table data as CSV, XLS and other formats')
source=("https://files.pythonhosted.org/packages/source/d/django-tables2/$_name-$pkgver.tar.gz")
sha256sums=('5a8b51b6c18ce5ec4edd4d0f23c55a8b15590854168b2e5c734118ee369dcbfd')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_name-$pkgver"
  local labels
  labels=$(find tests -name 'test_*.py' ! -name 'test_export.py' ! -name 'test_templatetags.py' | sed 's#\.py$##; s#/#.#g' | sort)
  PYTHONPATH="$PWD" python manage.py test $labels
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
