# Maintainer: araaha <ara.ahady@gmail.com>
pkgname=warpr
pkgver=0.1.0
pkgrel=1
pkgdesc='Keyboard pointer control for wlroots Wayland compositors, after warpd'
arch=(x86_64 aarch64)
url='https://github.com/araaha/warpr'
license=(GPL-3.0-or-later)
depends=(gcc-libs glibc libxkbcommon)
makedepends=(cargo)
optdepends=('grim: take the picture in screenshot mode'
            'libnotify: announce a screenshot')
conflicts=(warpr-bin)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7e62708fbbf87a7170d35979a9fcf20119a8686e4f68d23a5a89e0fec09f6373')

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
