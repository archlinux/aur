# Maintainer: Kohei Wada <https://github.com/Kohei-Wada>
#
# Kept in-tree as the source of truth; the AUR copy lives in
# aur.archlinux.org/ttymap-bin.git. Repackages the release's prebuilt
# x86_64 Linux archive and installs the same files as ttymap.
#
# Don't bump pkgver or sha256sums by hand: .github/workflows/aur.yml
# sets them on each release, as it does for packaging/PKGBUILD.

pkgname=ttymap-bin
_pkgname=ttymap
pkgver=0.21.0
pkgrel=1
pkgdesc='The world in your terminal. Pan it, tilt it into 3D, fly over it, and script all of it in Lua.'
arch=('x86_64')
url='https://github.com/Kohei-Wada/ttymap'
license=('MIT' 'Apache-2.0' 'OFL-1.1' 'ODbL-1.0')
depends=('git' 'glibc' 'libgcc' 'openssl-3')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!debug')
_archive="$_pkgname-v$pkgver-$CARCH-unknown-linux-gnu"
source_x86_64=("$_archive.tar.gz::$url/releases/download/v$pkgver/$_archive.tar.gz")
sha256sums_x86_64=('8b0597618890cbf718fa6a1f2a3f25fa53ea29388299083ae21ec61987f3af90')

package() {
  cd "$_archive"
  install -Dm755 ttymap "$pkgdir/usr/bin/ttymap"
  install -d "$pkgdir/usr/share/$_pkgname/lua"
  cp -r runtime/lua/. "$pkgdir/usr/share/$_pkgname/lua/"
  install -Dm644 runtime/init.lua "$pkgdir/usr/share/$_pkgname/init.lua"

  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
  install -Dm644 OFL-JetBrainsMono.txt "$pkgdir/usr/share/licenses/$pkgname/OFL-JetBrainsMono.txt"
  install -Dm644 ODbL-bridges.txt "$pkgdir/usr/share/licenses/$pkgname/ODbL-bridges.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
