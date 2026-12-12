# Maintainer: Nina Mayhew <ninamayhew@pm.me>
# Contributor: Matthew Gamble <git@matthewgamble.net>
# Contributor: Fergus Longley <ferguslongley at gmail dot com>
# Contributer: Alexandre Petitjean <alpetitjean at gmail dot com>

pkgname=mopidy-scrobbler
pkgver=3.1.1
pkgrel=1
pkgdesc="Mopidy extension for scrobbling played tracks to Last.fm"
arch=("any")
url="https://github.com/mopidy/mopidy-scrobbler"
license=("Apache")
depends=(
    "mopidy4>=4.0.2"
    "python"
    "python-pylast>=5.3"
    "python-pykka>=4.1"
    "python-httpx"
)
makedepends=(
    "python-build"
    "python-installer"
    "python-setuptools"
    "python-setuptools-scm"
    "python-wheel"
)
source=("https://files.pythonhosted.org/packages/8f/5f/1fff221adf0c7d1b378896ae1ba472efde736ccdae2febec3b4fcac9b0ed/mopidy_scrobbler-$pkgver.tar.gz")
sha256sums=("03af6d203784627e85ced3ad0670e45ff0a4b07a2ba51da0b8d105c1b845b78f")

build() {
    cd "mopidy_scrobbler-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "mopidy_scrobbler-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
