# Maintainer: Andrew Perkins <aperkins81@gmail.com>
#
# See ../../PACKAGING.md
# After tagging v$pkgver: updpkgsums && makepkg -s && namcap ... && makepkg --printsrcinfo > .SRCINFO

pkgname=chkntfs
pkgver=0.1.0
pkgrel=1
pkgdesc="Linux-native NTFS checker, repair, and read-only recovery tool"
arch=('x86_64' 'aarch64')
url="https://github.com/aperkins81/chkntfs"
license=('MIT')
depends=('gcc-libs')
optdepends=(
  'ntfs-3g: mount/probe the volume after repair; userspace NTFS utilities'
)
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('f74305602c6b1ed7499b277764259e5166b52fe4a161019c0ef3100091435e2d')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 chkntfs.1 "$pkgdir/usr/share/man/man1/chkntfs.1"
}
