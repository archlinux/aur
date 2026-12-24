# Maintainer: Nico <d3sox at protonmail dot com>
pkgname=uxplay
_gitname=UxPlay
pkgver=1.73.7
epoch=1
pkgrel=3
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
makedepends=('cmake')
install=uxplay.install
source=("$_gitname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz" "uxplay.desktop")
sha256sums=('65feb8732de666a7161a9e562aa603a7f5fe0ebb890c2a30c5e1a9c85c76309f'
            '6b43385942508d8c360e8360be52719cbf3899868f3560b245731d866fb245a3')

build() {
  cmake -B build -S "$_gitname-$pkgver" -W no-dev \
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
  install -Dm644 "$_gitname-$pkgver"/lib/llhttp/LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/llhttp-LICENSE-MIT"
  install -Dm644 uxplay.desktop -t "$pkgdir/usr/share/applications"
}
