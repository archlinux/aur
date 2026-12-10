# Maintainer: xscriptor xscriptordev x@xscriptor.com
pkgname=xfetch-git
_pkgname=xfetch
# Keep in sync with API_REF in install.sh.
_api_ref=83ed863cd3c8bce79c2a5a94022959be24bb6abb
pkgver=r247.f7f6978
pkgrel=1
pkgdesc="Custom system information tool for X (Rust)"
arch=('x86_64' 'aarch64')
url="https://github.com/xfetch-cli/xfetch"
license=('GPL-3.0-only')
depends=('gcc-libs')
makedepends=('git' 'cargo')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("git+$url.git" "git+https://github.com/xfetch-cli/api.git#commit=${_api_ref}")
sha256sums=('SKIP' 'SKIP')
options=('!lto')

pkgver() {
  cd "$_pkgname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features
}

package() {
  cd "$_pkgname"

  install -Dm755 "target/release/$_pkgname" "$pkgdir/usr/bin/$_pkgname"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
}
