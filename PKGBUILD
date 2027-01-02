# Maintainer: toxdes <hi@toxdes.com>
pkgname=vylk-bin
pkgver=3.1.8
pkgrel=1
pkgdesc="Lightweight, low-resource single-binary markdown notes editor"
arch=('x86_64' 'aarch64')
url="https://vylk.app"
license=('MIT')
depends=()
provides=("vylk=${pkgver}")
conflicts=(vylk)

source_x86_64=("vylk-${pkgver}.tar.gz::https://packages.toxdes.com/releases/vylk_3.1.8_linux_amd64.tar.gz")
sha256sums_x86_64=('8e2fcfe7e0d9fc77c9d9d2279a55dc75bb4379d6ec89ad90a10208b0ceb7256e')

source_aarch64=("vylk-${pkgver}.tar.gz::https://packages.toxdes.com/releases/vylk_3.1.8_linux_arm64.tar.gz")
sha256sums_aarch64=('35f053fb37680286e600974f08dc46fb5643584807fd98a0ba9271f5af0e2cab')

package() {
  bsdtar -xf "${srcdir}/vylk-${pkgver}.tar.gz" -C "${pkgdir}"
}
