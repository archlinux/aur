# Maintainer: Akrata
pkgname=kune-icon-theme
pkgver=2.0.0
pkgrel=1
pkgdesc="Custom Tela icon theme with Papirus apps and Breeze cursors"
arch=("any")
url="https://github.com/Akr4ta/kune-icon-theme"
license=("GPL3")
depends=('papirus-icon-theme')
makedepends=(git)
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Akr4ta/${pkgname}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('61ff661c617ed3e58697cd5999306b1b9771bed42d635f01a9ae494daa29f0c4')

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  install -dm755 "${pkgdir}/usr/share/icons/"
  for theme in kune-blue kune-blue-light kune-blue-dark kune-nokto kune-nokto-light kune-nokto-dark kune-mint kune-mint-light kune-mint-dark kune-indigo kune-indigo-light kune-indigo-dark kune-black kune-black-light kune-black-dark kune-brown kune-brown-light kune-brown-dark kune-green kune-green-light kune-green-dark kune-grey kune-grey-light kune-grey-dark kune-orange kune-orange-light kune-orange-dark kune-purple kune-purple-light kune-purple-dark kune-red kune-red-light kune-red-dark kune-yellow kune-yellow-light kune-yellow-dark kune-ubuntu kune-ubuntu-light kune-ubuntu-dark kune-dracula kune-dracula-light kune-dracula-dark kune-nord kune-nord-light kune-nord-dark kune-pink kune-pink-light kune-pink-dark kune-manjaro kune-manjaro-light kune-manjaro-dark; do
    cp -r $theme "${pkgdir}/usr/share/icons/"
  done
}
