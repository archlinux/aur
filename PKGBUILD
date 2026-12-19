pkgname=uefictl
pkgver=0.1.0
pkgrel=1
pkgdesc="Show UEFI settings as they appear in the firmware setup menu"
arch=('x86_64' 'aarch64')
url="https://github.com/madmoh/uefictl"
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
conflicts=('uefictl-git' 'uefictl-bin')
options=('!debug' '!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('bdac7ea66d61e49ef020f883bd6fced9802947090a7884842d9171ad368145fc')

build() {
  cd "uefictl-${pkgver}"
  cargo build --release --frozen
}

package() {
  cd "uefictl-${pkgver}"
  install -Dm755 target/release/uefictl "${pkgdir}/usr/bin/uefictl"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
