# Maintainer: Boris Brock <gabrielborisbrock@gmail.com>
pkgname=soundhive-bin
_appname=SoundHive
pkgver=1.3.2
pkgrel=1
pkgdesc='Fast browser for large sound effect libraries: search, audition, tag and drag sounds (prebuilt binary)'
arch=('x86_64')
url='https://github.com/BorisBrock/SoundHive'
license=('MIT')
depends=('alsa-lib' 'cairo' 'dbus' 'gcc-libs' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme'
         'libsoup3' 'webkit2gtk-4.1')
provides=('soundhive')
conflicts=('soundhive')
# Ship the released binary as it is
options=('!strip' '!debug')
source=("$pkgname-$pkgver.deb::$url/releases/download/v$pkgver/${_appname}_${pkgver}_amd64.deb"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/BorisBrock/SoundHive/v$pkgver/LICENSE")
sha256sums=('121a3f13e6374a6f8a7cae6a2075695accdc61855b8a8129caee302e782cd885'
            '90bc9218c32fb04e7384d8acbbeac4ea255d0823d3c53fec70a3b6679ef604ae')

package() {
  # makepkg has already unpacked the .deb; its data archive holds the /usr tree
  bsdtar -xf data.tar.* -C "$pkgdir"
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
