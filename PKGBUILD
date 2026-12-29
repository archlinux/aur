# Maintainer: Timofey Titovets
pkgname=rens-git
pkgver=0.2.3.r197.gadfdd78
pkgrel=1
pkgdesc='Native Kubernetes desktop app, the Freelens experience written in Rust'
arch=('x86_64')
url='https://github.com/rvvg/rens'
license=('Apache-2.0' 'MIT')
depends=('glibc' 'libgcc' 'libglvnd' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
makedepends=('cargo' 'clang' 'cmake' 'git')
optdepends=('kubectl: cluster shells and kubectl actions'
            'helm: chart installation, upgrades and rollbacks')
provides=('rens')
conflicts=('rens')
# Cargo does the LTO. The C objects of ring must not be GCC LTO bytecode.
options=('!lto')
source=('rens::git+https://github.com/rvvg/rens.git#branch=develop')
sha256sums=('SKIP')

pkgver() {
  cd rens
  printf '%s.r%s.g%s' \
    "$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -1)" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd rens
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd rens
  export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-target}"
  # makepkg sets SOURCE_DATE_EPOCH to the current time, and a new value makes cargo compile again
  # all C code and the crates that use it. So cargo gets a constant.
  SOURCE_DATE_EPOCH=0 cargo build --frozen --release -p rens
}

check() {
  cd rens
  export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-target}"
  # This test starts an interactive shell, which takes the terminal of makepkg.
  SOURCE_DATE_EPOCH=0 cargo test --frozen --workspace --profile ci -- --skip a_shell_keeps_the_cluster
}

package() {
  cd rens
  install -Dm755 "${CARGO_TARGET_DIR:-target}/release/rens" -t "$pkgdir/usr/bin/"
  install -Dm644 assets/app/rens.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 assets/app/rens.png -t "$pkgdir/usr/share/pixmaps/"
  install -Dm644 LICENSE NOTICE assets/LICENSE-freelens -t "$pkgdir/usr/share/licenses/$pkgname/"
}
