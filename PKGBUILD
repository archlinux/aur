# Maintainer: agony <27015 at riseup dot net>

pkgname=c2patool-git
pkgver=r564.bdb4903
pkgrel=1
pkgdesc='Tool for displaying and creating C2PA manifests (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/contentauth/c2patool'
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc' 'openssl')
makedepends=('cargo' 'git')
provides=('c2patool')
conflicts=('c2patool')
options=('!lto')
source=("c2patool::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd c2patool
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd c2patool
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd c2patool
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export OPENSSL_NO_VENDOR=1
  cargo build --frozen --release
}

check() {
  cd c2patool
  [[ "$(target/release/c2patool --version)" == 'c2patool '* ]]
  [[ "$(target/release/c2patool sample/C.jpg --info | tail -n 1)" == 'One manifest' ]]
}

package() {
  cd c2patool
  install -Dm755 target/release/c2patool -t "${pkgdir}/usr/bin"
  install -Dm644 LICENSE-MIT -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
