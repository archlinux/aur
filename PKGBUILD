# Maintainer: Yousef Alharbi <yo2w86@gmail.com>
pkgname=nmrs-tui-git
pkgver=0.2.0
pkgrel=1
pkgdesc="A fast Vim-friendly NetworkManager TUI built in Rust (git version)."
arch=('x86_64' 'aarch64')
url="https://github.com/y2w8/nmrs-tui"
license=('GPL-3.0-only')
depends=('networkmanager')
makedepends=('rust' 'git')
provides=('nmrs-tui')
conflicts=('nmrs-tui')
source=("git+https://github.com/y2w8/nmrs-tui.git")
sha256sums=('SKIP')

pkgver() {
  cd "nmrs-tui"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "nmrs-tui"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "nmrs-tui"
  cargo build --release --locked
}

package() {
  cd "nmrs-tui"
  install -Dm755 target/release/nmrs-tui "$pkgdir/usr/bin/nmrs-tui"
  install -Dm644 README.md "$pkgdir/usr/share/doc/nmrs-tui/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
