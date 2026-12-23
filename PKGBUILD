# Maintainer: agony <27015 at riseup dot net>

pkgname=all-smi-git
pkgver=r685.688cf15
pkgrel=1
pkgdesc='Command-line utility for monitoring GPU hardware (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/lablup/all-smi'
license=('Apache-2.0')
depends=('glibc' 'libdrm' 'libgcc')
makedepends=('cargo' 'git' 'protobuf')
provides=('all-smi')
conflicts=('all-smi')
options=('!lto')
backup=('etc/default/all-smi')
source=("all-smi::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd all-smi
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd all-smi
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd all-smi
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS+=" --remap-path-prefix=${srcdir}=/"
  cargo build --frozen --release -p all-smi -p all-smi-amd-plugin
}

check() {
  cd all-smi
  [[ "$(target/release/all-smi --version)" == 'all-smi '* ]]
  [[ "$(target/release/all-smi snapshot --format prometheus)" == *'version="'* ]]
  [[ "$(ALL_SMI_ENERGY_CURRENCY=EUR target/release/all-smi config print | grep '^currency')" == 'currency = "EUR"' ]]
}

package() {
  cd all-smi
  install -Dm755 target/release/all-smi -t "${pkgdir}/usr/bin"
  install -Dm755 target/release/liball_smi_amd.so -t "${pkgdir}/usr/lib/all-smi"
  install -Dm644 docs/man/all-smi.1 -t "${pkgdir}/usr/share/man/man1"
  install -Dm644 packaging/systemd/all-smi.service -t "${pkgdir}/usr/lib/systemd/system"
  install -Dm644 debian/all-smi.sysusers "${pkgdir}/usr/lib/sysusers.d/all-smi.conf"
  install -Dm644 debian/all-smi.default "${pkgdir}/etc/default/all-smi"
}
