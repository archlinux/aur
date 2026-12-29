# Maintainer: mtnezm <https://aur.archlinux.org/account/mtnezm>

pkgname=quorate-bin
pkgver=0.3.0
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
sha256sums=('19f5e1f75ecb7b8ae646e0e846a133b6f13fbcabcda30d87653db7e378b84c1b')

package() {
  cp -r --no-preserve=ownership usr "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/quorate" "$pkgdir/usr/share/licenses/$pkgname"
}
