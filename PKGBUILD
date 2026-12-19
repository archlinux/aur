pkgname=uefictl-git
pkgver=0.1.0.r0.g38dbdba
pkgrel=1
pkgdesc="Show UEFI settings as they appear in the firmware setup menu (Git version)"
arch=('x86_64' 'aarch64')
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

build() {
  cd uefictl
  cargo build --release --frozen
}

package() {
  cd uefictl
  install -Dm755 target/release/uefictl "${pkgdir}/usr/bin/uefictl"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
