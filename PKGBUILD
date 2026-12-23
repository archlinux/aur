# Maintainer: araaha <ara.ahady@gmail.com>
pkgname=warpr
pkgver=0.3.0
pkgrel=1
pkgdesc='Keyboard pointer control for wlroots Wayland compositors, after warpd'
arch=(x86_64 aarch64)
url='https://github.com/araaha/warpr'
license=(GPL-3.0-or-later)
depends=(gcc-libs glibc libxkbcommon)
makedepends=(cargo)
optdepends=('wl-clipboard: copy a picked colour'
            'libnotify: announce a screenshot or a picked colour')
conflicts=(warpr-bin)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8d4bb258289475dd8fe22040c0460f41eb72e1bcf0a60d3338ad0f7011da9471')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
  for shell in bash zsh fish; do
    ./target/release/warpr --completions "$shell" > "completion.$shell"
  done
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/warpr -t "$pkgdir/usr/bin/"
  install -Dm644 completion.bash "$pkgdir/usr/share/bash-completion/completions/warpr"
  install -Dm644 completion.zsh "$pkgdir/usr/share/zsh/site-functions/_warpr"
  install -Dm644 completion.fish "$pkgdir/usr/share/fish/vendor_completions.d/warpr.fish"
  install -Dm644 README.md config.example.toml -t "$pkgdir/usr/share/doc/$pkgname/"
}
