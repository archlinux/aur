# Maintainer: Patrick Northon <northon_patrick3@yahoo.ca>
# Contributor: Tomislav Ivek <tomislav.ivek@gmail.com>

pkgname='python-node-semver'
pkgver=0.9.2
pkgrel=1
pkgdesc="python version of node-semver"
arch=('any')
url="https://github.com/podhmo/${pkgname}"
license=('MIT')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
#checkdepends=('python-tests')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/podhmo/${pkgname}/archive/$pkgver.tar.gz")
sha512sums=('e81c6310514e8633f4dda194cd3aaf65dd89d2cf0bda9ddfeac6a111433af48fe7c0ae34ad1b2ad277e17d6a09ef91cd2fa1f3d79abebc57d5f74bbc3e19ca36')

_srcdir="$pkgname-$pkgver"

build() {
  cd "$_srcdir"
  python -m build --wheel --no-isolation
}

#check() {
#  cd "$_srcdir"
#  python -m test
#}

package() {
  cd "$_srcdir"
  python -m installer --destdir="$pkgdir" 'dist/'*.whl
}
