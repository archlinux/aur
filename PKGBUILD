# Maintainer: toroid contributors
# Source is the GitHub release tarball for tag v$pkgver;
# sha256sums finalized from that tarball with updpkgsums and
# test-built from it.
pkgname=toroid
pkgver=0.2.1
pkgrel=2
pkgdesc="Radio programming bench for the Baofeng UV-5R and Xindalong/Quansheng UV-K5, in Rust (CHIRP driver port)"
arch=('x86_64' 'aarch64')
url="https://github.com/auditor3d/toroid"
license=('GPL-3.0-or-later')
depends=()
optdepends=(
  'quickshell: graphical channel editor'
)
makedepends=('cargo')
install=toroid.install
source=("$pkgname-$pkgver.tar.gz::https://github.com/auditor3d/toroid/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7e206fa283747373378186a3d742275c68a6d849b3273d6391e09050531c49ba')

build() {
  cd "$pkgname-$pkgver"
  cargo build --release --locked --offline
}

check() {
  cd "$pkgname-$pkgver"
  cargo test --release --offline
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 ui/shell.qml -t "$pkgdir/usr/share/$pkgname/ui/"
  install -Dm644 assets/$pkgname.desktop "$pkgdir/usr/share/applications/$pkgname.desktop"
  install -Dm644 assets/$pkgname.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/$pkgname.svg"
  # Cable access with no group/re-login: tag USB serial ports for
  # the active local session (logind uaccess ACL). The .install
  # scriptlet reloads udev and re-triggers tty at install time.
  install -Dm644 assets/70-toroid.rules "$pkgdir/usr/lib/udev/rules.d/70-toroid.rules"
  install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
