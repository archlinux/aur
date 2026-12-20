# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sawari-git
pkgver=r6.93befcb
pkgrel=1
pkgdesc="Terminal audio visualizer with PulseAudio/PipeWire capture (cava alternative)"
arch=('x86_64' 'aarch64')
url="https://github.com/MortalSyndrome/sawari-vis"
license=('MIT')
depends=('glibc' 'libgcc' 'libpulse')
makedepends=('cargo' 'git')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
options=('!lto')
source=("${pkgname%-git}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${pkgname%-git}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "${pkgname%-git}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname%-git}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "${pkgname%-git}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "${pkgname%-git}"
  install -Dm755 "target/release/sawari" -t "${pkgdir}/usr/bin"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
  # Upstream declares MIT in Cargo.toml but ships no LICENSE file yet.
  if [[ -f LICENSE ]]; then
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  fi
}
