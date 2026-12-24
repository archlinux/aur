# Maintainer: Deon Spengler <deon@spengler.co.za>

pkgname=python-lifx-async
pkgver=8.1.5
pkgrel=1
pkgdesc="Library for controlling LIFX smart devices over the local network."
arch=(any)
url="https://github.com/Djelibeybi/lifx-async"
license=(UPL-1.0)
depends=('python')
makedepends=('python-build' 'python-installer' 'python-hatchling')
source=("https://github.com/Djelibeybi/lifx-async/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('a45c20f22e8ab99f214f2a699f15332274f17d37090715b7cc645f71f0391b66')

build() {
  cd "lifx-async-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "lifx-async-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
