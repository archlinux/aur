# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=localsend-gtk-bin
_pkgname=localsend-gtk
pkgver=1.19.2
pkgrel=1
pkgdesc='Share files to nearby devices, GTK 4 rewrite of the LocalSend desktop app (prebuilt)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/localsend-gtk'
license=('Apache-2.0')
depends=(
  'gcc-libs'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'graphene'
  'gtk4'
  'hicolor-icon-theme'
)
provides=("$_pkgname=$pkgver" 'localsend')
conflicts=("$_pkgname" 'localsend')
# The release binary is built on Arch Linux by the GitHub workflow and already stripped.
options=('!debug' '!strip')
# Release tags have no "v" prefix.
source=("$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
sha256sums=('c3d659afdd5f24d417f284f7bf7d329e954703e758542f67c622b8718895e8b1')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  install -Dm755 bin/localsend -t "$pkgdir/usr/bin"
  find share -type f -exec install -Dm644 {} "$pkgdir/usr/{}" \;
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
