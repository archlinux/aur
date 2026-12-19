# Maintainer: toxdes <hi@toxdes.com>
pkgname=vylk-bin
pkgver=3.1.7
pkgrel=1
pkgdesc="Lightweight, low-resource single-binary markdown notes editor"
arch=('x86_64' 'aarch64')
url="https://vylk.app"
license=('MIT')
depends=()
provides=("vylk=${pkgver}")
conflicts=(vylk)

source_x86_64=("vylk-${pkgver}.tar.gz::https://packages.toxdes.com/releases/vylk_3.1.7_linux_amd64.tar.gz")
sha256sums_x86_64=('ea23ce43addf3fa8530a9c747c3caad0ba7101d13f43bbc2d5f50e312eb68cd9')

source_aarch64=("vylk-${pkgver}.tar.gz::https://packages.toxdes.com/releases/vylk_3.1.7_linux_arm64.tar.gz")
sha256sums_aarch64=('fa721c39e072a5d91e570e5ceaad759803a9e02713e5062a0991c38c178f84d9')

package() {
  bsdtar -xf "${srcdir}/vylk-${pkgver}.tar.gz" -C "${pkgdir}"
}
