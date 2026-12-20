pkgname=uefictl-git
pkgver=0.2.0.r0.ge3ceed5
pkgrel=1
pkgdesc="Show the motherboard firmware (UEFI or legacy BIOS) settings as the setup menu shows them (git version)"
arch=('x86_64')
url="https://github.com/madmoh/uefictl"
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'git')
provides=("uefictl=${pkgver}")
conflicts=('uefictl' 'uefictl-bin')
options=('!debug' '!lto')
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd uefictl
  git describe --tags --long --abbrev=7 --match 'v[0-9]*' |
    sed -E 's/^v//; s/-([0-9]+)-g/.r\1.g/'
}

prepare() {
  cd uefictl
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd uefictl
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --release --frozen
}

package() {
  cd uefictl
  install -Dm755 target/release/uefictl "${pkgdir}/usr/bin/uefictl"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
