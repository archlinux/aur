# Maintainer: Matar <khaledmatar19733@gmail.com>
pkgname=gitfetch-python
pkgver=1.4.1
pkgrel=1
pkgdesc="A neofetch-style CLI tool for GitHub statistics"
arch=('any')
url="https://github.com/Matars/gitfetch"
license=('GPL-2.0')
depends=("python" "python-requests" "python-readchar" "python-webcolors")
makedepends=("python-build" "python-installer" "python-setuptools" "python-wheel")
provides=('gitfetch')
source=("$pkgname-$pkgver.tar.gz::https://github.com/Matars/gitfetch/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a31cfe96836f9636bd8945eea8796895691a7cc8f84a3a0476861b574101fca5')

build() {
    cd "gitfetch-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "gitfetch-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
