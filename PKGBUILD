# Maintainer: Kai Rollmann <bibabobilanz@kairollmann.de>
pkgname=bibabo-bilanz-bin
pkgver=1.1.0
pkgrel=1
pkgdesc="Buchhaltung für eine kleine GmbH: SKR04, Bilanz und GuV, ELSTER-Vorbereitung, Jahresabschluss"
arch=('x86_64')
url="https://kairollmann.de/bibabobilanz"
license=('LicenseRef-Proprietary')
depends=('webkit2gtk-4.1' 'gtk3' 'hicolor-icon-theme')
provides=('bibabo-bilanz')
conflicts=('bibabo-bilanz')
options=('!strip')
source=("https://kairollmann.de/bibabobilanz/releases/1.1.0/Bibabo-Bilanz_1.1.0_amd64.tar.gz")
sha256sums=('752ad0f7ec14f9d84dc9fb4168e462fd23ac9b0782a7cac401bd03a2b82f0c35')

package() {
  cp -a "${srcdir}/usr" "${pkgdir}/"
}
