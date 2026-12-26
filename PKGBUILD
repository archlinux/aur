pkgname=yusr-git
pkgver=0.1.1.r19.g2298342
pkgrel=1
pkgdesc='Search that finds Arabic however it was written, with an SQLite extension and a Neovim plugin'
arch=('x86_64' 'aarch64')
url='https://github.com/bilarabiya/yusr'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'git')
checkdepends=('sqlite')
optdepends=('sqlite: use the FTS5 tokenizer'
            'neovim: search inside the editor, after :packadd yusr')
provides=('yusr')
conflicts=('yusr')
options=('!debug' '!lto')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  printf '%s.r%s.g%s' "$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -1)" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$pkgname"
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname"
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p yusr -p yusr-sqlite
}

check() {
  cd "$pkgname"
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release -p yusr-core -p yusr -p yusr-sqlite
}

package() {
  cd "$pkgname"
  install -Dm755 target/release/yusr -t "$pkgdir/usr/bin"
  install -Dm755 target/release/libyusr.so -t "$pkgdir/usr/lib"
  local vim="$pkgdir/usr/share/nvim/site/pack/dist/opt/yusr"
  install -d "$vim"
  cp -r lua plugin "$vim"
  install -Dm644 LICENSE THIRD_PARTY.md -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
