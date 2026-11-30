# Maintainer: agony <27015 at riseup dot net>

pkgname=hindsight-cli
pkgver=1.3.0
pkgrel=1
pkgdesc='Command-line client for a semantic memory server for AI agents'
arch=('x86_64' 'aarch64')
url='https://github.com/vectorize-io/hindsight'
license=('MIT')
depends=('glibc' 'libgcc' 'openssl')
makedepends=('cargo')
optdepends=('npm: launch the web control plane with hindsight ui')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('9da37c0180d0ad86bbb457f981ec8a82e7ae535f1affc6068319e63889b145f1')

prepare() {
  cd "hindsight-${pkgver}/hindsight-cli"
  export RUSTUP_TOOLCHAIN=stable
  # Upstream ships no Cargo.lock for the CLI
  cargo generate-lockfile
  cargo fetch --locked --target host-tuple
}

build() {
  cd "hindsight-${pkgver}/hindsight-cli"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS="${RUSTFLAGS} --remap-path-prefix=${srcdir}=/usr/src/debug/${pkgbase} -A dead_code"
  cargo build --frozen --release
}

_hindsight_env() {
  export HOME="${srcdir}/home"
  export XDG_CONFIG_HOME="${HOME}/.config"
  export XDG_DATA_HOME="${HOME}/.local/share"
}

check() {
  cd "hindsight-${pkgver}/hindsight-cli"
  _hindsight_env
  [[ "$(target/release/hindsight --version)" == "hindsight ${pkgver}" ]]
  target/release/hindsight profile create demo --api-url http://localhost:8888 > /dev/null
  [[ "$(target/release/hindsight -o json profile show demo)" == *'"api_url": "http://localhost:8888"'* ]]
}

package() {
  cd "hindsight-${pkgver}"
  install -Dm755 hindsight-cli/target/release/hindsight -t "${pkgdir}/usr/bin"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
