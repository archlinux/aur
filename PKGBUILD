# Maintainer: bookshiyi
pkgname=rundrive-nightly-bin
pkgver=0.1.0.nightly.20261224.51524897835
pkgrel=1
pkgdesc="RunDrive is a Linux client that works with Microsoft OneDrive."
arch=('x86_64' 'aarch64')
url="https://github.com/bookshiyi/rundrive"
license=('MIT')
depends=('glibc' 'gcc-libs' 'wayland' 'libxkbcommon' 'fontconfig' 'freetype2' 'vulkan-icd-loader' 'xdg-desktop-portal')
optdepends=('xdg-desktop-portal-gtk: portal backend for GNOME'
         'xdg-desktop-portal-kde: portal backend for KDE')
provides=('rundrive')
conflicts=('rundrive')
options=('!lto')
source_x86_64=('rundrive-0.1.0-nightly.20261224.51524897835-x86_64-unknown-linux-gnu.tar.gz::https://github.com/bookshiyi/rundrive/releases/download/nightly/rundrive-0.1.0-nightly.20261224.51524897835-x86_64-unknown-linux-gnu.tar.gz')
source_aarch64=('rundrive-0.1.0-nightly.20261224.51524897835-aarch64-unknown-linux-gnu.tar.gz::https://github.com/bookshiyi/rundrive/releases/download/nightly/rundrive-0.1.0-nightly.20261224.51524897835-aarch64-unknown-linux-gnu.tar.gz')
sha256sums_x86_64=('46d231c251601359a7d62d14494e4583f0b5f17837dba16ae2f596abf7419fd6')
sha256sums_aarch64=('92f824b74023ade63aa1a9e8c0e57447b7ea593e783bba7222407da60aaa0c39')

package() {
  install -Dm755 "$srcdir/rundrive" "$pkgdir/usr/bin/rundrive"
  install -Dm644 "$srcdir/rundrive.desktop" "$pkgdir/usr/share/applications/rundrive.desktop"
  install -Dm644 "$srcdir/rundrive.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/rundrive.png"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/INSTALL.txt" "$pkgdir/usr/share/doc/$pkgname/INSTALL.txt"
}
