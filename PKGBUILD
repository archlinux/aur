# Maintainer: Allie Bayless <drbayless@gmail.com>
#
# Generated from packaging/aur/PKGBUILD.in by ./release.sh (cmd/release/aur.go).
# Edit the template in the TideFTP repository, not this file.

pkgname=tideftp-bin
pkgver=0.5.1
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
sha256sums_x86_64=('ac89a93411fc20133d50c80f477accfe05e9f3f83fe01dbb352ebf35c5cb9bda')
sha256sums_aarch64=('c5899401ec654395711173bd9c984748fd21bfc14dcd55a2fa449c5ccc0675ea')

package() {
  install -Dm755 "$srcdir/tideftp-linux-$CARCH" "$pkgdir/usr/bin/tideftp"
  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
