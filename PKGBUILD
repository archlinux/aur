# Maintainer: agony <27015 at riseup dot net>

pkgname=all-smi
pkgver=0.31.1
pkgrel=1
pkgdesc='Command-line utility for monitoring GPU hardware'
arch=('x86_64' 'aarch64')
url='https://github.com/lablup/all-smi'
license=('Apache-2.0')
depends=('glibc' 'libdrm' 'libgcc')
makedepends=('cargo' 'protobuf')
options=('!lto')
backup=('etc/default/all-smi')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('d9149c774e9b3e6598d35dc3c6b2c3e231f651f710f1344bde00b6266fe4c42f')

prepare() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS+=" --remap-path-prefix=${srcdir}=/"
  cargo build --frozen --release -p all-smi -p all-smi-amd-plugin
}

check() {
  cd "${pkgname}-${pkgver}"
  [[ "$(target/release/all-smi --version)" == "all-smi ${pkgver}" ]]
  [[ "$(target/release/all-smi snapshot --format prometheus)" == *"version=\"${pkgver}\""* ]]
  [[ "$(ALL_SMI_ENERGY_CURRENCY=EUR target/release/all-smi config print | grep '^currency')" == 'currency = "EUR"' ]]
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 target/release/all-smi -t "${pkgdir}/usr/bin"
  install -Dm755 target/release/liball_smi_amd.so -t "${pkgdir}/usr/lib/all-smi"
  install -Dm644 docs/man/all-smi.1 -t "${pkgdir}/usr/share/man/man1"
  install -Dm644 packaging/systemd/all-smi.service -t "${pkgdir}/usr/lib/systemd/system"
  install -Dm644 debian/all-smi.sysusers "${pkgdir}/usr/lib/sysusers.d/all-smi.conf"
  install -Dm644 debian/all-smi.default "${pkgdir}/etc/default/all-smi"
}
