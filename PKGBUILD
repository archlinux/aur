# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mousiki
pkgver=1.26.12.26.b5
pkgrel=1
pkgdesc="Fast, customizable TUI music player"
arch=('x86_64' 'aarch64')
url="https://github.com/itzender5820/mousiki"
license=('Apache-2.0')
depends=('curl' 'gcc-libs' 'glibc' 'zlib')
makedepends=('cmake')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('17214f7e52d168b8bb1e51eb755be76ee0ede46d86d0202c9d4f483c2c976c87')

build() {
  cmake -B build -S "${pkgname}-${pkgver}" -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  install -Dm755 build/mousiki -t "${pkgdir}/usr/bin"
  install -Dm644 "${pkgname}-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${pkgname}-${pkgver}/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
