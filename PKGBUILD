# Maintainer: jaboll <spexe0011@gmail.com>
# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>

pkgname=open-quickshare-bin
_pkgname="${pkgname%-bin}"
pkgver=0.19.0
pkgrel=2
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
  'r-quick-share'
  'rquickshare'
)

conflicts=(
  "$_pkgname"
)

options=('!debug')

source=("$url/releases/download/v$pkgver/${_pkgname}_${pkgver}_x86_64.deb")

sha256sums=('9295e9efd2e1d7561d295280b74cca30c45a6a4ec02823cdedbb9a4fb300d2fd')

package() {
  bsdtar -xf data.tar.* -C "$pkgdir/"
  # Ensure consistent application naming for Wayland icon handling.
  mv "$pkgdir/usr/bin/rquickshare" "$pkgdir/usr/bin/$_pkgname"
  for _icon in "$pkgdir"/usr/share/icons/hicolor/*/apps/rquickshare.png; do
    mv "$_icon" "${_icon%/*}/$_pkgname.png"
  done
  sed -i "s/rquickshare/$_pkgname/g" "$pkgdir/usr/share/applications/${_pkgname}.desktop"
}
