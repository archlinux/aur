# Maintainer: agony <27015 at riseup dot net>

pkgname=pqsniff
pkgver=0.3.0
pkgrel=1
pkgdesc='Passive TLS, QUIC and SSH handshake logger that shows post-quantum key exchange'
arch=('x86_64' 'aarch64' 'armv7h' 'armv6h')
url='https://github.com/xydac/pqsniff'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        'pqsniff@.service')
sha256sums=('be6a315de01abead33e0a90c9df65a668ceb0261f919e0d56b61d3572fa993c0'
            '779d3ffd5cb34115fbbcb8f7826c269a7679bbce438c0c0ff75ed28666b99022')

prepare() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "${pkgname}-${pkgver}"
  [[ "$(target/release/pqsniff --version)" == "pqsniff ${pkgver}" ]]
  [[ "$(printf '%s\n' '{"t":1796354566,"proto":"tcp","client":"192.0.2.10","server":"198.51.100.20","port":443,"sni":"demo.example.com","chosen":"X25519MLKEM768","pq":true}' \
    | TZ=UTC target/release/pqsniff --report /dev/stdin | head -n1)" == 'pqsniff report: 1 connections, 2026-12-04 03:22 to 2026-12-04 03:22' ]]
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 target/release/pqsniff -t "${pkgdir}/usr/bin"
  install -Dm644 "${srcdir}/pqsniff@.service" -t "${pkgdir}/usr/lib/systemd/system"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
