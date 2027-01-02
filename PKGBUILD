# Maintainer: fox1e <git@work.fox1e.dev>

pkgname=wizardchat-bin
_tag=v26.12.13
_version=26.12.13
pkgver=26.12.13
pkgrel=1
pkgdesc='Simple, Secure, Magical Matrix client'
arch=('x86_64')
url='https://wizardchat.org'
license=('AGPL-3.0-only')
depends=('gtk3' 'libayatana-appindicator' 'nss' 'alsa-lib' 'mesa' 'libxkbcommon' 'libxkbcommon-x11' 'at-spi2-core' 'cups' 'libpipewire')
provides=('wizardchat')
conflicts=('wizardchat')
options=('!debug')
source=("https://gitlab.com/api/v4/projects/wizardchat%2Fwizardchat/packages/generic/wizardchat-desktop/${_tag}/wizardchat-${_version}-linux-x86_64.tar.gz")
sha256sums=('e245b66356ff7838caf0a9817d450817a3f2a032e0cccc478e054c1c1eb66365')

package() {
  install -d "${pkgdir}/usr"
  cp -a "${srcdir}/bin" "${srcdir}/lib" "${srcdir}/share" "${pkgdir}/usr/"
  mv "${pkgdir}/usr/share/licenses/org.wizardchat.WizardChat" "${pkgdir}/usr/share/licenses/${pkgname}"
}
