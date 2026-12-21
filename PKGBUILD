# Maintainer: Felix Yan <felixonmars@archlinux.org>
# Maintainer: Julien Virey <julien.virey+aur@gmail.com>

pkgname=python-apscheduler
_name=apscheduler
pkgver=3.11.4
pkgrel=1
pkgdesc="In-process task scheduler with Cron-like capabilities"
url="https://github.com/agronholm/apscheduler"
license=('MIT')
arch=('any')
depends=('python' 'python-setuptools' 'python-six' 'python-pytz' 'python-tzlocal')
makedepends=("python-build" "python-packaging" "python-wheel" "python-installer" "python-setuptools-scm")
optdepends=(
  'python-twisted: For schedulers/twisted'
  'python-tornado: For schedulers/tornado'
  'python-gevent: For schedulers/gevent'
  'python-sqlalchemy: For jobstores/sqlalchemy'
  'python-kazoo: For jobstores/zookeeper'
  'python-pymongo: For jobstores/mongo'
  'python-redis: For jobstores/redis'
)
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
b2sums=('43379bdc63d332fb7ca096cd13f7cf0ce7b7eeecc73d45fafefb7022cb214d3ce734c194b2750a264308563aa19290e539c80ba1f181c02804ddf7ba7dec4410')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -D -m 644 LICENSE.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
}
