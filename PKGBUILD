# Maintainer: Phillip Schichtel <phillip@schich.tel>
# Contributor: Gonçalo Camelo Neves Pereira <goncalo_pereira@outlook.pt>

pkgname=can-utils
pkgver=2026.12
_pkgname=can-utils-${pkgver}
pkgrel=1
pkgdesc="Linux-CAN / SocketCAN user space applications"
arch=('x86_64' 'armv6h' 'armv7h' 'aarch64' 'riscv64')
url="https://github.com/linux-can/can-utils"
license=('GPL-2.0-only')
conflicts=("can-utils-git")
source=("git+https://github.com/linux-can/can-utils.git#commit=v${pkgver}")
sha256sums=('a8f8c0b9c73e7c142d2e520fd4cf65c6b4063b5d4d6786a766f47640989dfe6c')
makedepends=('git' 'cmake' 'ninja')

build() {
    cd can-utils
    cmake -GNinja -DCMAKE_INSTALL_PREFIX="/usr" .
    ninja
}

package() {
    cd can-utils
    DESTDIR="$pkgdir/" ninja install
}
