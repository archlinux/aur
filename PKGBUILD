# Maintainer: hronro <hronro@gmail.com>
#
# Installs NativeWarden's Linux app and the nw command-line client as a release built them,
# from the release's own archive, so nothing is compiled here. This file is made by
# linux/packaging/package.sh --pkgbuild-bin, which fills in the version from core/Cargo.toml;
# a release fills in the checksums of its archives.
pkgname=nativewarden-bin
pkgver=0.1.5
pkgrel=1
pkgdesc='Unofficial client for Bitwarden and Vaultwarden: desktop app and nw command-line client (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/hronro/nativewarden'
license=('GPL-3.0-or-later')
depends=('gtk4' 'libadwaita' 'pango' 'cairo' 'glib2' 'glibc' 'gcc-libs' 'hicolor-icon-theme')
optdepends=('openssh: use the SSH keys in the vault with ssh'
            'xdg-desktop-portal: read an authenticator key from a QR code on the screen')
provides=("nativewarden=$pkgver")
conflicts=('nativewarden')
# The programs were stripped as they were packaged.
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/nativewarden-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/nativewarden-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('5c12e6e2fa2a6b8b1f2bf417c7ece1f02a191ef70a50e66d932d0e4ecfa065cb')
sha256sums_aarch64=('232a4f771de3398250a30dc7ed494dc02706c7ed7b6c0a89a41b9161ad448e6c')

package() {
  cd "nativewarden-$pkgver-linux-$CARCH"
  DESTDIR="$pkgdir" ./install.sh /usr
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
