# Maintainer: fox1e <git@work.fox1e.dev>

pkgname=wizardchat-bin
_tag=v26.12.11
_version=26.12.11
pkgver=26.12.11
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
sha256sums=('434242dea86b1eb58a316365f871baa06f34352e4d64b7237d91c20a92fbadc6')

package() {
  install -d "${pkgdir}/usr"
  cp -a "${srcdir}/bin" "${srcdir}/lib" "${srcdir}/share" "${pkgdir}/usr/"
  mv "${pkgdir}/usr/share/licenses/org.wizardchat.WizardChat" "${pkgdir}/usr/share/licenses/${pkgname}"
}
