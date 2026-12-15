pkgname=laurel-audit
pkgver=0.8.3
pkgrel=1
pkgdesc='Transform Linux Audit logs for SIEM usage'
arch=('x86_64' 'aarch64')
url='https://github.com/threathunters-io/laurel'
license=('GPL-3.0')
depends=('acl' 'audit')
makedepends=('cargo' 'clang')
conflicts=('laurel-audit-bin' 'laurel-audit-git')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('c86679bf7968c77e478622aa2ee2ad8a3b1c376a10a1eef73c7cca2b595488f3')

prepare() {
  cd "laurel-${pkgver}"

  sed -i \
    's|^path = /usr/local/sbin/laurel$|path = /usr/bin/laurel|' \
    etc/audit/plugins.d/laurel.conf

  cargo fetch --locked
}

build() {
  cd "laurel-${pkgver}"

  CARGO_TARGET_DIR=target cargo build --release --frozen
}

check() {
  cd "laurel-${pkgver}"

  CARGO_TARGET_DIR=target cargo test --frozen
}

package() {
  cd "laurel-${pkgver}"

  local docdir="${pkgdir}/usr/share/doc/${pkgname}"
  local doc
  local -a docs=(
    'man/laurel.8.md'
    'man/laurel-about.7.md'
    'man/laurel-audit-rules.7.md'
    'INSTALL.md'
    'README.md'
    'performance.md'
  )

  install -Dm755 target/release/laurel \
    "${pkgdir}/usr/bin/laurel"

  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  install -Dm644 etc/laurel/config.toml \
    "${docdir}/config.toml.example"

  install -Dm644 etc/audit/plugins.d/laurel.conf \
    "${docdir}/laurel.conf.example"

  for doc in "${docs[@]}"; do
    install -Dm644 "${doc}" "${docdir}/${doc##*/}"
  done
}
