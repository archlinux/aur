# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=bulwark-bin
_pkgname=bulwark
pkgver=0.1.0
pkgrel=1
pkgdesc='Configuration tool for the GameSir G7 Pro controller, over its cable or 2.4 GHz dongle (prebuilt)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/bulwark'
license=('GPL-3.0-only')
depends=(
  'cairo'
  'glib2'
  'glibc'
  'graphene'
  'gtk4'
  'hicolor-icon-theme'
  'libgcc'
  'libusb'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!debug')
install="$_pkgname.install"
# Built on Arch Linux by the upstream release workflow. Tags have no "v".
source=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
sha256sums=('48e5f23207f4dac6e3915076061557c4ecd4fb06ac3c8e17852f44e365901bb8')

package() {
  cp -a usr "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/$_pkgname" "$pkgdir/usr/share/licenses/$pkgname"
}
