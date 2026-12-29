# Maintainer: Javad Rajabzadeh <ja7ad@live.com>

pkgname=hydra-cli
_pkgname=hydra
pkgver=2.0.0
pkgrel=1
pkgdesc="Transfer files over many connections and mirrors at once"
arch=('x86_64' 'aarch64')
url="https://github.com/Sensifai-BV/hydra"
license=('GPL-3.0-or-later')
depends=('gcc-libs' 'glibc')
makedepends=('cargo' 'git')
conflicts=('hydra' 'hydra-download-manager' 'hydra-download-manager-bin')
source=("git+$url.git#tag=v$pkgver")
b2sums=('SKIP')

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p hya-cli
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen -p hya-cli
}

package() {
  cd "$_pkgname"
  scripts/stage-cli.sh target/release/hydra "$pkgdir/usr"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
