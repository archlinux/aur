# Maintainer: fox1e <git@work.fox1e.dev>

pkgname=wizardchat-bin
_tag=v26.12.7
_version=26.12.7
pkgver=26.12.7
pkgrel=1
pkgdesc='Simple, secure, magical Matrix client'
arch=('x86_64')
url='https://wizardchat.org'
license=('AGPL-3.0-only')
depends=('gtk3' 'libayatana-appindicator' 'nss' 'alsa-lib' 'mesa' 'libxkbcommon' 'at-spi2-core' 'cups' 'libpipewire')
provides=('wizardchat')
conflicts=('wizardchat')
options=('!debug')
source=("https://gitlab.com/api/v4/projects/wizardchat%2Fwizardchat/packages/generic/wizardchat-desktop/${_tag}/wizardchat-${_version}-linux-x86_64.tar.gz")
sha256sums=('699b18a542a5cc7213043d96689a1df318c277e8e4f39cc0e6958b58d3833622')

package() {
  cp -a "${srcdir}/usr" "${pkgdir}/"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
