# Maintainer: Aleksandr Makunin <aleksandr@makunin.com>

pkgname=libregate-connect-bin
_version=1.0.0-beta.2
pkgver=${_version/-/}
pkgrel=1
pkgdesc='LibreGate VPN client powered by Mihomo, built with Tauri'
arch=('x86_64')
url='https://github.com/LibreGate/releases'
license=('GPL-3.0-only')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3'
         'libayatana-appindicator' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
optdepends=('polkit: authorize TUN service management from the desktop')
provides=("libregate-connect=$pkgver")
# The upstream binary ships shared Clash Verge helpers in /usr/bin.
conflicts=('libregate-connect' 'clod-clash' 'clash-verge-bin' 'clash-verge-rev'
           'clash-verge-rev-bin' 'clash-verge-rev-autobuild-bin')
options=('!strip' '!debug')
install=libregate-connect.install
_deb="libregate-connect-${_version}-amd64.deb"
source=("${_deb}::${url}/releases/download/v${_version}/LibreGate.Connect_${_version}_amd64.deb")
noextract=("${_deb}")
sha256sums=('5ddaaaacfb9090977eca044b4e9891ec0b2d543b32a5f5cffe8c03861c0649e2')

package() {
  ar p "$srcdir/$_deb" data.tar.gz | bsdtar --no-same-owner -xzf - -C "$pkgdir"
  # Tells the app that pacman owns its files, so it does not update itself.
  install -Dm644 /dev/null "$pkgdir/usr/lib/LibreGate Connect/package-managed"
}
