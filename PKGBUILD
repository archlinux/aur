# Maintainer: jaboll <spexe0011@gmail.com>
# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>

pkgname=open-quickshare-bin
_pkgname="${pkgname%-bin}"
pkgver=0.20.0
pkgrel=1
pkgdesc="Complete Quick Share implementation for Linux with Bluetooth LE and Wi-Fi Direct"
arch=('x86_64')
url="https://github.com/ignotusbucius/${_pkgname}"
license=('GPL-3.0-only')

depends=(
  'gtk3'
  'libgcc'
  'dbus'
  'glib2'
  'gdk-pixbuf2'
  'hicolor-icon-theme'
  'cairo'
  'glibc'
  'libsoup3'
  'webkit2gtk-4.1'
  'bluez'
  'networkmanager'
)

optdepends=(
  'wpa_supplicant: Wi-Fi Direct support with a compatible NetworkManager backend'
  'bluez-utils: Bluetooth troubleshooting utilities'
)

provides=(
  "$_pkgname"
  "r-quick-share"
)

conflicts=(
  "$_pkgname"
  "r-quick-share"
)

options=('!debug')

source=("$url/releases/download/v$pkgver/${_pkgname}_${pkgver}_x86_64.deb")

sha256sums=('5baee18ce331ee21e242fb06aad755473403ee3d4a138b9482900316a659fa54')

package() {
  bsdtar -xf data.tar.* -C "$pkgdir/"
}
