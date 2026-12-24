# Maintainer: Agil Mammadov <mammadovagil@tutamail.com>
pkgname=gazan
pkgver=0.6.0
pkgrel=2
pkgdesc="Browse, upload, download and manage cloud files with a GTK4 interface"
arch=('any')
url="https://github.com/subhangadirli/gazan"
license=('GPL-3.0-or-later')
depends=(python gtk4 libadwaita rsync python-gobject)
makedepends=(python-build python-installer python-wheel python-setuptools)
source=("$pkgname-$pkgver.tar.gz::https://github.com/subhangadirli/gazan/archive/v$pkgver.tar.gz")
sha256sums=('fcd1b5f3dddf052154b82cd639459e6a69f7d3a91023d9860fde240245e4f7e4')

build() {
    cd "$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
