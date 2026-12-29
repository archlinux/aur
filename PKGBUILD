# Maintainer: mtnezm <https://aur.archlinux.org/account/mtnezm>

pkgname=quorate-bin
pkgver=0.3.0
pkgrel=2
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
sha256sums=('3c69d3334fc58777043b15b16bfb0b912daa49f99e654dd62686f096c34a4a78')

package() {
  cp -r --no-preserve=ownership usr "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/quorate" "$pkgdir/usr/share/licenses/$pkgname"
}
