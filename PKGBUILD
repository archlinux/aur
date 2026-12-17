# Maintainer: Sayed H. Fatimi <sayedhfatimi@users.noreply.github.com>
pkgname=fleetdeck-bin
pkgver=0.1.4
pkgrel=1
pkgdesc="Open-source BYOK desktop multi-cloud compute control plane powered by convex-fleet"
arch=('x86_64')
url="https://github.com/sayedhfatimi/fleetdeck"
license=('Apache-2.0')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator' 'libsecret' 'hicolor-icon-theme')
provides=('fleetdeck')
conflicts=('fleetdeck')
options=('!strip' '!emptydirs')
source_x86_64=("fleetdeck-${pkgver}.deb::https://github.com/sayedhfatimi/fleetdeck/releases/download/v${pkgver}/fleetdeck_${pkgver}_linux_x64_installer.deb")
sha256sums_x86_64=('4629d7b1f3d605b5471aaa8e134029e1c6c7d19a04b187983406970f40dda78a')

package() {
  bsdtar -xf "${srcdir}/data.tar."* -C "${pkgdir}"
}
