# Maintainer: Alexander Epaneshnikov <alex19ep@archlinux.org>
# Contributor: Mathieu Réquillart <mathieu.requillart@gmail.com>

pkgname=mpd2mpris
pkgver=0.13.1
pkgrel=1
pkgdesc="MPRIS 2 D-Bus bridge for the Music Player Daemon"
arch=('any')
url="https://github.com/b0bbywan/mpd2mpris"
license=('GPL-3.0-or-later')
depends=('python' 'python-dbus-fast' 'python-mpd2>=3.1' 'python-mpd2<3.2')
makedepends=('python-build' 'python-installer' 'python-setuptools')
checkdepends=('python-pytest' 'python-pytest-asyncio')
optdepends=(
  'mpd: connect to a local Music Player Daemon'
  'python-musicbrainzngs: look up cover art via MusicBrainz and Cover Art Archive'
)
conflicts=('mpdris2')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha512sums=('d5ea93a371811ee29d5854ec30b00dbbf56861829cedba3a00314a64815ac4c6fec69e52c6333ea68a45dcebb1f7b11d21067e795c3856e46e3a7948a48acaea')
b2sums=('dd2560ea1c5845aa2520eae6ff8f6d557443b8ff49e9145a6ef1c0883adce0b0ce731b6cb1cbf2c7fd413cdd605b22286e6149dbf830ba08123981e51f7718aa')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  python -m pytest -q
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 data/user/mpd2mpris.service -t "$pkgdir/usr/lib/systemd/user/"
  install -Dm644 data/dbus-1/org.mpris.MediaPlayer2.mpd.service -t "$pkgdir/usr/share/dbus-1/services/"
  install -Dm644 data/mpd2mpris.conf -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 data/mpd2mpris.1 -t "$pkgdir/usr/share/man/man1/"
}
