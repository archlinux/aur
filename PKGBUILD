# Maintainer: fox1e <git@work.fox1e.dev>

pkgname=wizardchat-bin
_tag=v26.12.10
_version=26.12.10
pkgver=26.12.10
pkgrel=1
pkgdesc='Simple, secure, magical Matrix client'
arch=('x86_64')
url='https://wizardchat.org'
license=('AGPL-3.0-only')
depends=('gtk3' 'libayatana-appindicator' 'nss' 'alsa-lib' 'mesa' 'libxkbcommon' 'libxkbcommon-x11' 'at-spi2-core' 'cups' 'libpipewire')
provides=('wizardchat')
conflicts=('wizardchat')
options=('!debug')
source=("https://gitlab.com/api/v4/projects/wizardchat%2Fwizardchat/packages/generic/wizardchat-desktop/${_tag}/wizardchat-${_version}-linux-x86_64.tar.gz")
sha256sums=('a2d1ee6ced981cea1307b19ddb206742a8484cd6fdf6cb259090729d16558606')

package() {
  cp -a "${srcdir}/usr" "${pkgdir}/"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
