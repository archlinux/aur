# Maintainer: bookshiyi
pkgname=rundrive-nightly-bin
pkgver=0.1.0.nightly.20261225.51728306081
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
source_x86_64=('rundrive-0.1.0-nightly.20261225.51728306081-x86_64-unknown-linux-gnu.tar.gz::https://github.com/bookshiyi/rundrive/releases/download/nightly/rundrive-0.1.0-nightly.20261225.51728306081-x86_64-unknown-linux-gnu.tar.gz')
source_aarch64=('rundrive-0.1.0-nightly.20261225.51728306081-aarch64-unknown-linux-gnu.tar.gz::https://github.com/bookshiyi/rundrive/releases/download/nightly/rundrive-0.1.0-nightly.20261225.51728306081-aarch64-unknown-linux-gnu.tar.gz')
sha256sums_x86_64=('f6891457eb5d1375938431cda8940925db7f75720ca6dbc34a659d3958cd9dcf')
sha256sums_aarch64=('c6eccf82e8a9bf6392dbb24f17f0900995ff0b206878179601bd4ba8956f3ff4')

package() {
  install -Dm755 "$srcdir/rundrive" "$pkgdir/usr/bin/rundrive"
  install -Dm644 "$srcdir/io.github.bookshiyi.rundrive.desktop" "$pkgdir/usr/share/applications/io.github.bookshiyi.rundrive.desktop"
  install -Dm644 "$srcdir/rundrive.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/rundrive.png"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/INSTALL.txt" "$pkgdir/usr/share/doc/$pkgname/INSTALL.txt"
}
