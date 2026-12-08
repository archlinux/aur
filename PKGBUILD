# Maintainer: Stefan Tatschner <stefan.tatschner@mailbox.org>

pkgname=oscnotify
pkgver=0.1.0
pkgrel=1
pkgdesc='Send desktop notifications via terminal escape sequences (kitty OSC 99, OSC 777, OSC 9)'
arch=(any)
url="https://codeberg.org/rumpelsepp/oscnotify"
license=("EUPL-1.2")
depends=(
	"python"
)
makedepends=(
	"python-uv-build"
	"python-build"
	"python-installer"
)
checkdepends=(
	"python-pytest"
	"python-hypothesis"
)
source=("$pkgname-$pkgver.tar.gz::https://codeberg.org/rumpelsepp/oscnotify/archive/v${pkgver}.tar.gz")
sha256sums=('e52c3147a39969b6481a0039a0a6f52df515bf9fae5061d850581eb609a8f48e')

build() {
	cd "$pkgname"
	python -m build --wheel --no-isolation --skip-dependency-check
}

check() {
	cd "$pkgname"
	python -m installer --destdir=test_dir dist/*.whl
	local site_packages=$(python -c "import site; print(site.getsitepackages()[0])")
	PYTHONPATH="$PWD/test_dir/$site_packages:$PWD" python -m pytest -v tests
}

package() {
	cd "$pkgname"
	python -m installer --destdir="$pkgdir" dist/*.whl
}
