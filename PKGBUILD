# Maintainer: 0ldkettle <packages at noon-commander dot app>

# Rendered by packaging/aur/update.sh for release.yml (ADR 0090); edit this template, never the
# PKGBUILD in the AUR.

pkgname=noon-commander-bin
_pkgname=noon-commander
pkgver=0.5.0
pkgrel=1
pkgdesc='Two-panel terminal file manager where SFTP hosts work just like the local disk (static binary of the release)'
arch=('x86_64' 'aarch64')
url='https://github.com/noon-commander/noon-commander'
license=('GPL-3.0-or-later')
depends=('openssh')
optdepends=(
  'fd: find files by name (f f)'
  'ripgrep: search the text of files (f /)'
  'xdg-utils: open files in their applications (g x)'
  'zoxide: jump to frequent directories (g z)'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# The binary is static and already stripped (ADR 0089).
options=('!debug' '!strip')
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('c06d6bdfd54e222c751e7de6d04ea515d41576a915c37b35be6013fdab1af86e')
sha256sums_aarch64=('9e8fe2da4fa3bdfd3194f0e4ffb2d9099340ef1e0cf9a31c0b98f93eeb0ff11c')

package() {
  cd "$_pkgname-$pkgver-$CARCH-unknown-linux-musl"
  install -Dm755 noc -t "$pkgdir/usr/bin/"
}
