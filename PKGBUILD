# Maintainer: Hamza Abdelmoumene <ph_abdelmoumene@esi.dz>
#
# AUR package for lyrics-tool. This builds from the tagged GitHub release.
# After bumping pkgver, refresh the checksum with:  updpkgsums
# and regenerate .SRCINFO with:                     makepkg --printsrcinfo > .SRCINFO
pkgname=lyrics-tool
pkgver=0.3.0
pkgrel=1
pkgdesc="Cross-platform terminal lyrics visualizer and LRC/WLRC toolkit"
arch=('any')
url="https://github.com/hamza-abdelmoumene/lyrics-tool"
license=('MIT')
depends=(
  'python'
  'python-mutagen'
  'python-yaml'
  'python-pillow'
)
optdepends=(
  'python-syncedlyrics: more lyric sources when LRCLIB has none (AUR)'
  'playerctl: live player sync for the visualizer (lyricsooo)'
  'ffmpeg: read audio durations when processing (lyricsooo-cook)'
  'python-pyfiglet: hundreds of extra art fonts'
)
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
checkdepends=('python-pytest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('f506ac60e026c93318f6216f90d7c98b1dad645bc1176f8f2392e9298226c122')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  # The suite needs no player, audio or network.
  PYTHONPATH=src python -m pytest -q
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
