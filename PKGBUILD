# Maintainer: jaboll <spexe0011@gmail.com>
# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>

pkgname=open-quickshare-bin
_pkgname="${pkgname%-bin}"
pkgver=0.21.0
pkgrel=1
pkgdesc="Complete Quick Share implementation for Linux with Bluetooth LE and Wi-Fi Direct"
arch=('x86_64')
url="https://github.com/ignotusbucius/${_pkgname}"
license=('GPL-3.0-only')

depends=(
  'bash'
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

sha256sums=('94dc3401278fce74d595c48862f5364289f6cb2da46252b301e3badebdc8d806')

package() {
  bsdtar -xf data.tar.* -C "$pkgdir/"
}
