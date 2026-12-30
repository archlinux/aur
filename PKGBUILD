pkgname=uefictl
pkgver=0.3.0
pkgrel=1
pkgdesc="Show the motherboard firmware (UEFI or legacy BIOS) settings as the setup menu shows them"
arch=('x86_64')
url="https://github.com/madmoh/uefictl"
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
conflicts=('uefictl-git' 'uefictl-bin')
options=('!debug' '!lto')
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('25c650f825b331b49922ccbab37c0bb523cfeececbd3a081913246b7d8eedcde')

prepare() {
  cd "uefictl-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "uefictl-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --release --frozen
}

package() {
  cd "uefictl-${pkgver}"
  install -Dm755 target/release/uefictl "${pkgdir}/usr/bin/uefictl"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
