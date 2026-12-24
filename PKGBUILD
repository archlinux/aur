# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: Energetix/Dark Nebula <https://github.com/Jobanny-Friki>

pkgname=python-tempren
_pkgname=tempren
pkgver=1.5.0
pkgrel=1
pkgdesc="Powerful file renaming utility using flexible template expressions"
arch=('any')
url="https://github.com/idle-code/tempren"
license=('GPL-3.0-or-later')
depends=('python' 'python-astunparse')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-poetry-core')
_tag="v${pkgver}"
_srcdir="tempren-${pkgver}"
source=("$_pkgname-$pkgver.tar.gz::https://codeload.github.com/idle-code/tempren/tar.gz/refs/tags/$_tag")
sha256sums=('04a021c9fd1893ffbf3c3b836a139b28e5d72148003cd46dcc9684a2a9317625')

build() {
	cd "$_srcdir"
	python -m build --wheel --no-isolation
}

package() {
	cd "$_srcdir"
	python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
	install -Dm644 MANUAL.md "$pkgdir/usr/share/doc/$_pkgname/MANUAL.md"
	install -Dm644 CONTRIBUTING.md "$pkgdir/usr/share/doc/$_pkgname/CONTRIBUTING.md"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
}
