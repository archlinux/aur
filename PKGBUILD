# Maintainer: toxdes <hi@toxdes.com>
pkgname=quectop-hub-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Dashboard and data collector for quectop probes"
arch=('x86_64' 'aarch64')
url="https://github.com/toxdes/quectop"
license=('MIT')
depends=('quectop')
provides=("quectop-hub=${pkgver}")
conflicts=(quectop-hub)

source_x86_64=("quectop-hub-${pkgver}.tar.gz::https://packages.toxdes.com/releases/quectop-hub_0.2.0_linux_amd64.tar.gz")
sha256sums_x86_64=('c217c7419d906a345ec31d4288fbdc416d979922dd58652ef3033a3b76431238')

source_aarch64=("quectop-hub-${pkgver}.tar.gz::https://packages.toxdes.com/releases/quectop-hub_0.2.0_linux_arm64.tar.gz")
sha256sums_aarch64=('aef120c79d9b79d7573c92d186210d8d8e58ac0d47605ba2f323e2f83cbf4c0a')

package() {
  bsdtar -xf "${srcdir}/quectop-hub-${pkgver}.tar.gz" -C "${pkgdir}"
}
