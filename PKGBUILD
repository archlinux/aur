# Maintainer: Allie Bayless <drbayless@gmail.com>
#
# Generated from packaging/aur/PKGBUILD.in by ./release.sh (cmd/release/aur.go).
# Edit the template in the TideFTP repository, not this file.

pkgname=tideftp-bin
pkgver=0.5.2
pkgrel=1
pkgdesc="Keyboard-first terminal file transfer client for SFTP, FTP and FTPS with a two-pane layout and a real transfer queue"
arch=('x86_64' 'aarch64')
url="https://github.com/allisonhere/TideFTP"
license=('MIT')
provides=("tideftp=$pkgver")
conflicts=('tideftp')
optdepends=(
  'wl-clipboard: clipboard support on Wayland'
  'xclip: clipboard support on X11'
  'xsel: clipboard support on X11 (alternative to xclip)'
)
# Upstream ships a static, already-stripped binary; re-stripping it only
# produces an empty debug package.
options=('!strip' '!debug')

source=("LICENSE-$pkgver::$url/raw/v$pkgver/LICENSE")
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/tideftp-linux-x86_64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/tideftp-linux-aarch64.tar.gz")
sha256sums=('7ded3abde5f4be92306e0ee24c6db97b1825e4eaa1b8fd473669c521f5a409dd')
sha256sums_x86_64=('1f51637376f2b9c1f2fec8f615dd5a4cd99794014c8a52538222afec9d77c8e3')
sha256sums_aarch64=('25f504a24d77968fa681427fd4502a3e1c8f20c9b90b7d450ee2412793cb192c')

package() {
  install -Dm755 "$srcdir/tideftp-linux-$CARCH" "$pkgdir/usr/bin/tideftp"
  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
