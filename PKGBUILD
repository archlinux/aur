# Maintainer: kleintux <reg-archlinux AT klein DOT tuxli DOT ch>
# Contributor: Frey da Costa <frey.costa@proton.me>
# Contributor: Donovan Glover <https://donovan.is/>

pkgname=hyprnome
pkgver=0.3.1
pkgrel=2
pkgdesc="GNOME-like workspace switching in Hyprland"
arch=('x86_64')
url="https://github.com/donovanglover/hyprnome"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/$pkgver.tar.gz")
sha256sums=('ac10388bcc593910b9be50653fe5d9d7948594a9d565ad3e9ffb68a890b8edc3')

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
  export CARGO_TARGET_DIR=target
  RUSTFLAGS="$RUSTFLAGS -A missing_docs" cargo test --frozen --test get_next_id --test get_previous_id
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 "target/release/$pkgname" -t "$pkgdir/usr/bin/"

  install -Dm644 "target/completions/_$pkgname" -t "$pkgdir/usr/share/zsh/site-functions/"
  install -Dm644 "target/completions/$pkgname.bash" "$pkgdir/usr/share/bash-completion/completions/$pkgname"
  install -Dm644 "target/completions/$pkgname.fish" -t "$pkgdir/usr/share/fish/vendor_completions.d/"
  install -Dm644 "target/man/$pkgname.1" -t "$pkgdir/usr/share/man/man1/"

  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
