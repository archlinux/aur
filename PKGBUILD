# Maintainer: Alexander Tagirov [aur @tagirov.cc]

pkgname=rusk
pkgver=1.0.0
pkgrel=1
pkgdesc="A cross-platform terminal task/prompt manager with a minimalist interface"
arch=("x86_64")
url="https://github.com/tagirov/rusk"
license=("GPL-3.0-only")
depends=("glibc" "libgcc" "sqlite")
makedepends=("cargo")
optdepends=(
  "curl: a database or sync over http(s)"
  "git: a commit for every save"
  "openssh: a database or sync over ssh"
)
options=("!debug")
install=rusk.install
source=("rusk-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('436b2f37e873281a9f8ef518f6bcea535859c76d54dc08676ebd373c1173dfee')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  # The SQLite of the system, not the one that comes with the crate
  export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
  cargo build --frozen --release --features backend-sqlite
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 target/release/rusk "$pkgdir/usr/bin/$pkgname"
  install -Dm644 man/rusk.1 "$pkgdir/usr/share/man/man1/rusk.1"

  install -Dm644 completions/rusk.bash "$pkgdir/usr/share/bash-completion/completions/rusk"
  install -Dm644 completions/rusk.zsh "$pkgdir/usr/share/zsh/site-functions/_rusk"
  install -Dm644 completions/rusk.fish "$pkgdir/usr/share/fish/vendor_completions.d/rusk.fish"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" ./*.md
}
