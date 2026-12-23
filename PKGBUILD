# Maintainer: agony <27015 at riseup dot net>

pkgname=roughenough-git
pkgver=r659.0e7ee82
pkgrel=1
pkgdesc='Roughtime (RFC 10049) server and client (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/int08h/roughenough'
license=('Apache-2.0 OR MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'git')
provides=('roughenough')
conflicts=('roughenough')
options=('!lto')
source=("roughenough::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd roughenough
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd roughenough
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd roughenough
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release \
    -p roughenough-client -p roughenough-server -p roughenough-keys \
    --features reporting,release
}

check() {
  cd roughenough
  local _bin="${PWD}/target/release" _server _rc=0
  local _pubk='3b6a27bcceb6a42d62a3a8d02a6f0d73653215771de243a63ac048a18b59da29'
  [[ "$("${_bin}/roughenough_client" --version)" == 'roughenough-client '* ]]
  [[ "$("${_bin}/roughenough_server" --version)" == 'roughenough-server '* ]]
  [[ "$("${_bin}/roughenough_keys" --version)" == 'roughenough-keys '* ]]
  [[ "$("${_bin}/roughenough_client" --help)" == *'--report'* ]]
  "${_bin}/roughenough_server" --insecure-zero-seed --interface 127.0.0.1 --port 28445 --quiet &
  _server=$!
  sleep 1
  "${_bin}/roughenough_client" -q -t 5 -k "${_pubk}" 127.0.0.1 28445 || _rc=$?
  kill "${_server}"
  wait "${_server}"
  (( _rc == 0 ))
}

package() {
  cd roughenough
  install -Dm755 target/release/roughenough_{client,server,keys} -t "${pkgdir}/usr/bin"
  install -Dm644 LICENSE-MIT -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
