# Maintainer: mtnezm <https://aur.archlinux.org/account/mtnezm>

pkgname=quorate-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Desktop client for Proxmox VE clusters (prebuilt)"
arch=('x86_64')
url="https://github.com/mtnezm/quorate"
license=('MIT')
depends=(
  'dbus'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'libgcc'
  'webkit2gtk-4.1'
)
optdepends=('org.freedesktop.secrets: store API tokens (required to add clusters)')
provides=("quorate=$pkgver")
conflicts=('quorate')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/quorate-$pkgver-$pkgrel-x86_64.tar.gz")
sha256sums=('7ad956e73f0e120e8776f16e258ba193d6ad7e604c2fdb3d28f6d7ea0e57d428')

package() {
  cp -r --no-preserve=ownership usr "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/quorate" "$pkgdir/usr/share/licenses/$pkgname"
}
