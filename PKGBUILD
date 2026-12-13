# Maintainer: PixelcrafterEXE <57109813+PixelcrafterEXE@users.noreply.github.com>

pkgname=studip-fuse
pkgver=3.10
pkgrel=1
pkgdesc="FUSE driver that mounts the files of your Stud.IP courses as a read-only file system"
arch=('any')
url="https://github.com/PixelcrafterEXE/studip-fuse"
license=('GPL-3.0-or-later')
depends=(
  'fuse2'
  'python'
  'python-aiofiles'
  'python-aiohttp'
  'python-appdirs'
  'python-attrs'
  'python-beautifulsoup4'
  'python-lxml'
  'python-markdownify'
  'python-more-itertools'
  'python-oauthlib'
  'python-pyrsistent'
  'python-refuse'
  'python-tabulate'
  'python-yaml'
  'python-yarl'
)
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('bb4a4019287c60dcf4105d3d4114ddcc3a0ee7c134fedf9a0a9c48984ed42bd0')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
