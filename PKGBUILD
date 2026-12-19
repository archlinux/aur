# Maintainer: PixelcrafterEXE <57109813+PixelcrafterEXE@users.noreply.github.com>

pkgname=studip-fuse
pkgver=3.12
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
sha256sums=('6415ee610b0b6137a5c0c3ee38fb6986aef7c6cba052b6209905a44d5eb9aca7')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
