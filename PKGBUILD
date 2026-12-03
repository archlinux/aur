# Maintainer: Aleksandr Makunin <aleksandr@makunin.com>

pkgname=clod-clash-bin
pkgver=0.1.16
pkgrel=1
pkgdesc='A cross-platform GUI proxy client powered by Mihomo, built with Tauri.'
arch=('x86_64')
url='https://github.com/Mrvibecodic/clod-clash'
license=('GPL-3.0-only')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3'
         'libayatana-appindicator' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
optdepends=('polkit: authorize TUN service management from the desktop')
provides=("clod-clash=$pkgver")
# The upstream binary ships shared Clash Verge helpers in /usr/bin.
conflicts=('clod-clash' 'clash-verge-bin' 'clash-verge-rev'
           'clash-verge-rev-bin' 'clash-verge-rev-autobuild-bin')
options=('!strip')
_deb="clod-clash-${pkgver}-amd64.deb"
source=("${_deb}::${url}/releases/download/clod-v${pkgver}/Clod.Clash_amd64.deb")
noextract=("${_deb}")
sha256sums=('9ec9b6a32e660127c6e688097d6eb6a7421599ea1a621efb2857cfdec83fbebb')

package() {
  ar p "$srcdir/$_deb" data.tar.gz | bsdtar --no-same-owner -xzf - -C "$pkgdir"
}
