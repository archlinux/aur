# Maintainer: jaboll <spexe0011@gmail.com>
# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>

pkgname=open-quickshare-bin
_pkgname="${pkgname%-bin}"
pkgver=0.19.0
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
  #Fix icon handling on Wayland. Binary, desktop file, and icons need to be the same name when using tauri.
  mv "${pkgdir}/usr/bin/rquickshare" "${pkgdir}/usr/bin/open-quickshare"
  cd "${pkgdir}/usr/share/icons/hicolor"
  for _size in {32,128,256}
  do
	  _size2=${_size}
	  [[ "256" = "${_size}" ]] && _size2="${_size}@2"
	  mv ${_size}x${_size2}/apps/rquickshare.png ${_size}x${_size2}/apps/open-quickshare.png
  done
  sed -i 's/rquickshare/open-quickshare/g' "$pkgdir/usr/share/applications/${_pkgname}.desktop"
}
