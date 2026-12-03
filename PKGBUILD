# Maintainer: Andrew Perkins <aperkins81@gmail.com>
#
# See ../../PACKAGING.md
# After tagging v$pkgver: updpkgsums && makepkg -s && namcap ... && makepkg --printsrcinfo > .SRCINFO

pkgname=chkntfs
pkgver=0.20.0
pkgrel=1
pkgdesc="Linux-native NTFS checker, repair, and read-only recovery tool"
arch=('x86_64' 'aarch64')
url="https://github.com/aperkins81/chkntfs"
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=(
  'ntfs-3g: mount/probe the volume after repair; userspace NTFS utilities'
  'smartmontools: optional SMART health in info/check/rescue'
)
makedepends=('cargo')
checkdepends=('ntfs-3g')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b12eff045a3d3a2d4ce844b6036e4052a531b588a2a9003235588c1bc6338a92')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS="${RUSTFLAGS:-} -D warnings"
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export RUSTFLAGS="${RUSTFLAGS:-} -D warnings"
  cargo test --frozen
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 chkntfs.1 "$pkgdir/usr/share/man/man1/chkntfs.1"
}
