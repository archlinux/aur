# Maintainer: araaha <ara.ahady@gmail.com>
pkgname=warpr
pkgver=0.3.2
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
sha256sums=('4826a4dd388fa3492f5820f1931d2f77c0d0593350d65de1adbbae6b45403e07')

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
