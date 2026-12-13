# Maintainer: Sayed H. Fatimi <sayedhfatimi@users.noreply.github.com>
pkgname=fleetdeck-bin
pkgver=0.1.0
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
sha256sums_x86_64=('5efcd1ece85bbffb63697f757c279f2ee4ebb9021deb793273aa317a9ccae88a')

package() {
  bsdtar -xf "${srcdir}/data.tar."* -C "${pkgdir}"
}
