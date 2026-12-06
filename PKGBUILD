# Maintainer: Runewarp Maintainers <maintainers@runewarp.com>
# Contributor: dtcristo
pkgname=runewarp
pkgver=0.3.0
pkgrel=1
pkgdesc='Ingress tunneling platform for exposing local services over outbound QUIC'
arch=('x86_64' 'aarch64')
url='https://runewarp.com'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs')
makedepends=('cargo' 'git')
conflicts=('runewarp-bin' 'runewarp-git')
options=('!lto')
source=("runewarp::git+https://github.com/runewarp/runewarp.git#commit=5521290417f9b67878738e1d965e569e0bac923e")
sha256sums=('SKIP')

prepare() {
  cd "${srcdir}/runewarp"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${srcdir}/runewarp"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  RUNEWARP_BUILD_COMMIT='5521290417f9b67878738e1d965e569e0bac923e' cargo build --frozen --release
}

check() {
  cd "${srcdir}/runewarp"
  ./target/release/runewarp --version
}

package() {
  cd "${srcdir}/runewarp"
  install -Dm755 target/release/runewarp "${pkgdir}/usr/bin/runewarp"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/runewarp/README.md"
  install -Dm644 CHANGELOG.md "${pkgdir}/usr/share/doc/runewarp/CHANGELOG.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/runewarp/LICENSE"
}
