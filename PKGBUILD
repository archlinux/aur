# Maintainer: Yash Patil <yashpatil.pvt@gmail.com>
pkgname=memtemp-git
pkgver=r5.897144c
pkgrel=1
pkgdesc="A btop-style Linux system monitor TUI with dedicated dashboards"
arch=('x86_64')
url="https://github.com/Real-Yash/memtemp"
license=('MIT')
depends=('gcc-libs')
makedepends=('cargo' 'git')
provides=('memtemp')
conflicts=('memtemp')
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd memtemp
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd memtemp
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd memtemp
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd memtemp
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen
}

package() {
  cd memtemp
  install -Dm755 "target/release/memtemp" "${pkgdir}/usr/bin/memtemp"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
