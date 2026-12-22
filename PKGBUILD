# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: Energetix/Dark Nebula <https://github.com/Jobanny-Friki>

pkgname=python-maestro-cli
_pkgname=maestro-cli
pkgver=2.1.0
pkgrel=1
pkgdesc="Play songs (or any audio) in the terminal, feature-full music player"
arch=('any')
url="https://github.com/PrajwalVandana/maestro-cli"
license=('MIT')
depends=('python' 'python-mpv' 'mpv' 'python-mutagen' 'python-requests' 'youtube-dl')
makedepends=('python-build' 'python-installer' 'python-wheel')
_tag="${pkgver}"
_srcdir="maestro-cli-${pkgver}"
source=("$_pkgname-$pkgver.tar.gz::https://codeload.github.com/PrajwalVandana/maestro-cli/tar.gz/refs/tags/$_tag")
sha256sums=('39d6f60c5eeb5d2f5fd061470d82d857aa9ad3719b2e325866d0a9e3c002695d')

build() {
	cd "$_srcdir"
	rm -rf dist
	python -m build --wheel --no-isolation
}

package() {
	cd "$_srcdir"
	python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
