pkgname=tymaat
pkgver=0.3.1
pkgrel=1
pkgdesc="Develops software with an AI agent from a human-written, sectioned specification"
arch=('x86_64' 'aarch64')
url="https://github.com/x71c9/tymaat"
license=('MIT')
depends=('glibc')
makedepends=('rust')

source=("$pkgname-$pkgver.tar.gz::https://codeload.github.com/x71c9/$pkgname/tar.gz/refs/tags/v$pkgver")
sha256sums=("1cb9d06cc67a4774175d4f3e3552d989bc09f7a3ccabbd46ea03c20a2c1afc4c")

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/tymaat"
  "target/release/tymaat" completion bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/tymaat"
  "target/release/tymaat" completion zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_tymaat"
  "target/release/tymaat" completion fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/tymaat.fish"
  "target/release/tymaat" completion bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/tym"
  "target/release/tymaat" completion zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_tym"
  "target/release/tymaat" completion fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/tym.fish"
  ln -s tymaat "$pkgdir/usr/bin/tym"
}
