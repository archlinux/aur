# Maintainer: Aaron Roque Fonseca <https://github.com/aaronroquefonseca>
# TEMPLATE for AUR `linux-trackpad-driver-app-bin` (Trackpad Studio, prebuilt).
#
# DO NOT publish this file directly. render-aur.sh fills 0.1.13 and
# 37df41b7eba2cad81cd2491281098080e67229b4dbacfd2cad84560fff61eeb3. The binary comes from the release's .deb. See
# packaging/arch/README.md for the contract.

pkgname=linux-trackpad-driver-app-bin
pkgver=0.1.13
pkgrel=1
pkgdesc="Trackpad Studio, an optional settings app for linux-trackpad-driver — prebuilt binary"
arch=('x86_64')
url="https://github.com/aaronroquefonseca/linux-trackpad-driver"
license=('MIT' 'Apache-2.0')
# The source and -git drivers also provide the -bin name: with no driver
# installed this pulls the prebuilt one, otherwise it keeps the one you have.
depends=('cairo' 'glib2' 'glibc' 'graphene' 'gtk4' 'hicolor-icon-theme' 'libadwaita' 'libgcc' 'linux-trackpad-driver-bin>=0.1.7' 'pango')
provides=("linux-trackpad-driver-app=$pkgver")
conflicts=('linux-trackpad-driver-app')
options=('!debug')
source=("https://github.com/aaronroquefonseca/linux-trackpad-driver/releases/download/v$pkgver/linux-trackpad-driver-app_$pkgver-1_amd64.deb")
sha256sums=('37df41b7eba2cad81cd2491281098080e67229b4dbacfd2cad84560fff61eeb3')

package() {
  bsdtar -xf data.tar.* -C "$pkgdir"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  mv "$pkgdir/usr/share/doc/linux-trackpad-driver-app/copyright" "$pkgdir/usr/share/licenses/$pkgname/"
  rm -r "$pkgdir/usr/share/doc"
}
