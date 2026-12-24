# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: Energetix/Dark Nebula <https://github.com/Jobanny-Friki>

pkgname=python-wayback-archive
pkgver=1.6.0
pkgrel=1
pkgdesc="Download and archive complete websites from the Wayback Machine for offline viewing"
arch=('any')
url="https://github.com/GeiserX/Wayback-Archive"
license=('GPL-3.0-or-later')
depends=('python' 'python-requests' 'python-beautifulsoup4' 'python-lxml' 'python-dotenv' 'python-rcssmin' 'python-rjsmin')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
checkdepends=('python-pytest' 'python-pillow')
optdepends=('python-pillow: image optimisation' 'python-minify-html: HTML minification (AUR)')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('ec115602f6f52bd66624b4fad38c794fcf07dfe2faa36d69e36e3acd7a83381c')

build() {
	cd "Wayback-Archive-$pkgver"
	python -m build --wheel --no-isolation
}

check() {
	cd "Wayback-Archive-$pkgver"
	python -m pytest tests -v
}

package() {
	cd "Wayback-Archive-$pkgver"
	python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
