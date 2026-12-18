# Maintainer: toxdes <hi@toxdes.com>
pkgname=quectop-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Lightweight Linux resource monitor"
arch=('x86_64' 'aarch64')
url="https://github.com/toxdes/quectop"
license=('MIT')
depends=()
provides=("quectop=${pkgver}")
conflicts=(quectop)

source_x86_64=("quectop-${pkgver}.tar.gz::https://packages.toxdes.com/releases/quectop_0.2.0_linux_amd64.tar.gz")
sha256sums_x86_64=('026ad17370d11843f16ccb9bb01eddc8f08f3d7313c0079bde2b59a764a12d2b')

source_aarch64=("quectop-${pkgver}.tar.gz::https://packages.toxdes.com/releases/quectop_0.2.0_linux_arm64.tar.gz")
sha256sums_aarch64=('f78b2707162e88f5477ead87db0d38964238cc8263f180ef9d306cee2143d7e2')

package() {
  bsdtar -xf "${srcdir}/quectop-${pkgver}.tar.gz" -C "${pkgdir}"
}
