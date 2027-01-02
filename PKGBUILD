# Maintainer: TheElevatedOne <adam.mlady@elevated.red>

pkgname=sda-gtk4-bin
_pkgname=sda-gtk4
pkgver=0.1.0
pkgrel=2
pkgdesc='Choose which application opens which type of file: a GTK 4 rewrite of selectdefaultapplication (prebuilt)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/selectdefaultapplication-gtk4'
license=('GPL-3.0-or-later')
depends=('libgcc' 'libstdc++' 'glibc' 'glib2' 'gtk4' 'shared-mime-info')
optdepends=('desktop-file-utils: mimeinfo.cache, the order of applications that are nobody'"'"'s default')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# The release binary is built on Arch Linux by the GitHub workflow and already stripped.
options=('!debug' '!strip')
# Release tags have no "v" prefix.
source_x86_64=("$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
sha256sums_x86_64=('433e88783e5f19135e10da1a35fa658bbb0fb5ed8a8e001874a4d459f681f0b6')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  install -Dm755 bin/sda-gtk4 -t "$pkgdir/usr/bin"
  find share -type f -exec install -Dm644 {} "$pkgdir/usr/{}" \;
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
