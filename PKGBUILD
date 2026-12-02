# Maintainer: faris0x <farisalfarhan@icloud.com>
#
# Source build for the AUR. The GitHub release packages are produced from a
# prebuilt static binary by packaging/yap/PKGBUILD and YAP.

pkgname=mut
pkgver=2.0.0
pkgrel=2
pkgdesc="Terminal LaTeX studio with an embedded engine and Shelf file packs"
arch=('x86_64')
# makepkg adds -flto to CFLAGS when LTO is enabled, and ring's C sources then
# become GCC LTO objects that rustc's link step cannot read. Rust does its own
# LTO from the release profile, so the C side does not need it.
options=('!lto')
url="https://github.com/faris0x/muT"
license=('AGPL-3.0-only')
depends=('gcc-libs')
makedepends=('cargo' 'rust' 'git')
optdepends=(
  'git: project checks and version control'
  'kitty: page preview graphics'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/faris0x/muT/archive/v$pkgver.tar.gz")
sha256sums=('d4e7b5b2e89fd905c4194572f6d4d5477df647d1ea2e3c338dc329a1abe35f14')

build() {
  cd "$srcdir/muT-$pkgver"
  cargo build --release --locked
}

package() {
  cd "$srcdir/muT-$pkgver"
  install -Dm755 target/release/mut "$pkgdir/usr/bin/mut"
  install -Dm644 resources/mut.desktop "$pkgdir/usr/share/applications/mut.desktop"
  install -Dm644 resources/mut.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/mut.svg"
  install -Dm644 resources/mut.1 "$pkgdir/usr/share/man/man1/mut.1"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/mut/LICENSE"
  install -Dm644 NOTICE "$pkgdir/usr/share/licenses/mut/NOTICE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/mut/README.md"
}
