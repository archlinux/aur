# Maintainer: podwright contributors
pkgname=podwright
pkgver=0.4.0
pkgrel=1
pkgdesc="iPod manager in Rust: browse, export and safely write classic iPods (gtkpod alternative)"
arch=('x86_64' 'aarch64')
url="https://github.com/auditor3d/podwright"
license=('GPL-3.0-or-later')
depends=()
optdepends=(
  'quickshell: graphical interface'
  'libgpod: hash58 Classic database writes (dlopened at runtime)'
  'hfsprogs: fsck.hfsplus for journaled HFS+ iPods'
  'udisks2: automount and eject'
)
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::https://github.com/auditor3d/podwright/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('eaf3477edc5e4f5212c1063607c0556e97cd932014e817a775796738d3491d4a')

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
  install -Dm644 packaging/$pkgname.desktop "$pkgdir/usr/share/applications/$pkgname.desktop"
  install -Dm644 assets/$pkgname.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/$pkgname.svg"
  install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md PARITY.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
