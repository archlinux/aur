# Maintainer: Runewarp Maintainers <maintainers@runewarp.com>
# Contributor: dtcristo
pkgname=runewarp-git
pkgver=0.3.0.r0.g0000000
pkgrel=2
pkgdesc='Ingress tunneling platform for exposing local services over outbound QUIC'
arch=('x86_64' 'aarch64')
url='https://runewarp.com'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs')
makedepends=('cargo' 'git')
provides=('runewarp')
conflicts=('runewarp' 'runewarp-bin')
options=('!lto')
source=("runewarp::git+https://github.com/runewarp/runewarp.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/runewarp"
  local ver
  ver="$(awk '
    /^\[package\]/ { in_pkg = 1; next }
    /^\[/ { in_pkg = 0 }
    in_pkg && /^[[:space:]]*version[[:space:]]*=[[:space:]]*"/ {
      sub(/^[^"]*"/, "")
      sub(/".*$/, "")
      gsub(/-/, "")
      print
      exit
    }
  ' Cargo.toml)"
  if [ -z "$ver" ]; then
    echo "failed to read package version from Cargo.toml" >&2
    return 1
  fi
  printf '%s.r%s.g%s\n' \
    "$ver" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "${srcdir}/runewarp"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${srcdir}/runewarp"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  RUNEWARP_BUILD_COMMIT="$(git rev-parse HEAD)" cargo build --frozen --release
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
  install -Dm644 packaging/systemd/runewarp-endpoint.service "${pkgdir}/usr/lib/systemd/system/runewarp-endpoint.service"
  install -Dm644 packaging/systemd/runewarp-relay.service "${pkgdir}/usr/lib/systemd/system/runewarp-relay.service"
}
