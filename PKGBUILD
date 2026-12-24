# Maintainer: Nico <d3sox at protonmail dot com>
pkgname=uxplay-git
_gitname=UxPlay
pkgver=r1586.026f9ba
pkgrel=1
pkgdesc="AirPlay Unix mirroring server"
arch=('x86_64' 'aarch64')
url="https://github.com/FDH2/$_gitname"
license=('GPL-3.0-or-later' 'LGPL-2.1-or-later' 'MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'glib2' 'openssl' 'libplist' 'avahi' 'libx11' 'dbus' 'gstreamer' 'gst-plugins-base' 'gst-plugins-base-libs'
         'gst-plugins-good' 'gst-plugins-bad' 'gst-libav')
optdepends=('gst-plugin-va: VA-API hardware video decoding'
            'python-gobject: Bluetooth LE beacon (uxplay-beacon.py)'
            'python-psutil: Bluetooth LE beacon (uxplay-beacon.py)'
            'python-dbus: Bluetooth LE beacon with BlueZ'
            'python-pyserial: Bluetooth LE beacon with a BleuIO dongle')
makedepends=('cmake' 'git')
conflicts=('uxplay')
provides=('uxplay')
install=uxplay.install
source=("git+$url.git" "uxplay.desktop")
sha256sums=('SKIP'
            '6b43385942508d8c360e8360be52719cbf3899868f3560b245731d866fb245a3')

pkgver() {
  cd "$srcdir/$_gitname"

  # Get the version number.
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cmake -B build -S "$_gitname" -W no-dev \
    -D CMAKE_BUILD_TYPE=None \
    -D CMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build

  # keep the beacon's Python modules out of PATH, Python follows the symlink to find them
  install -d "$pkgdir/usr/lib/uxplay"
  mv "$pkgdir/usr/bin/uxplay-beacon.py" "$pkgdir"/usr/bin/uxplay_beacon_module_*.py "$pkgdir/usr/lib/uxplay/"
  ln -s /usr/lib/uxplay/uxplay-beacon.py "$pkgdir/usr/bin/uxplay-beacon.py"

  # upstream installs the user service only as documentation
  install -Dm644 "$pkgdir/usr/share/doc/uxplay/systemd/uxplay.service" -t "$pkgdir/usr/lib/systemd/user"
  install -Dm644 "$_gitname"/lib/llhttp/LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/llhttp-LICENSE-MIT"
  install -Dm644 uxplay.desktop -t "$pkgdir/usr/share/applications"
}
