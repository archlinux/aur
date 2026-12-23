# Maintainer: Andrea Cattaneo <aur@runme.sh>
pkgname=i3altlayout
pkgver=1.1.5
pkgrel=1
pkgdesc="i3wm efficient screen real estate"
arch=('any')
url="https://github.com/deadc0de6/i3altlayout"
license=("GPL-3.0-only")
depends=("python-i3ipc" "python-docopt")
makedepends=("python-build" "python-installer" "python-setuptools" "python-wheel")
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/deadc0de6/i3altlayout/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=("ba6900858283fd7d71146bd315f9c3422cc46acdd04095dc08bf1ebb641b6475")

build() {
    cd "${pkgname}-${pkgver}"
    python -m build --wheel --no-isolation
}
package() {
    cd "${pkgname}-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
