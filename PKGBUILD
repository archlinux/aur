# Maintainer: bookshiyi
pkgname=rundrive-nightly-bin
pkgver=0.1.0.nightly.20261226.51899751097
pkgrel=1
pkgdesc="RunDrive is a Linux client that works with Microsoft OneDrive."
arch=('x86_64' 'aarch64')
url="https://github.com/bookshiyi/rundrive"
license=('MIT')
depends=('glibc' 'gcc-libs' 'wayland' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'fontconfig' 'freetype2' 'xdg-desktop-portal')
optdepends=('xdg-desktop-portal-gtk: portal backend for GNOME'
         'xdg-desktop-portal-kde: portal backend for KDE')
provides=('rundrive')
conflicts=('rundrive')
options=('!lto')
source_x86_64=('rundrive-0.1.0-nightly.20261226.51899751097-x86_64-unknown-linux-gnu.tar.gz::https://github.com/bookshiyi/rundrive/releases/download/nightly/rundrive-0.1.0-nightly.20261226.51899751097-x86_64-unknown-linux-gnu.tar.gz')
source_aarch64=('rundrive-0.1.0-nightly.20261226.51899751097-aarch64-unknown-linux-gnu.tar.gz::https://github.com/bookshiyi/rundrive/releases/download/nightly/rundrive-0.1.0-nightly.20261226.51899751097-aarch64-unknown-linux-gnu.tar.gz')
sha256sums_x86_64=('f82803e491ac38c89695cc7d774899d6e3e2416bb6775ed247e96a8b98bec473')
sha256sums_aarch64=('ae9bfaae369a03ccd0233ec848c4391af2195b4856cf50495825d8dc15323d2b')

package() {
  install -Dm755 "$srcdir/rundrive" "$pkgdir/usr/bin/rundrive"
  install -Dm644 "$srcdir/io.github.bookshiyi.rundrive.desktop" "$pkgdir/usr/share/applications/io.github.bookshiyi.rundrive.desktop"
  install -Dm644 "$srcdir/rundrive.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/rundrive.png"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/INSTALL.txt" "$pkgdir/usr/share/doc/$pkgname/INSTALL.txt"
}
