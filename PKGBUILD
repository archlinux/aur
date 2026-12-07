# Maintainer: Aliee <bazartroy531@@gmail.com>
# Contributor: John Patrick <john.patrick@gmail.com>

pkgname=neo-candy-icons
_pkgname=neo-candy-icons
pkgver=26.11.07
pkgrel=1
pkgdesc="Neo candy icons"
arch=('any')
url="https://github.com/erikdubois/${_pkgname}"
license=('GPL-3.0-or-later')
options=('!strip' '!emptydirs')
# Swapping the dash to an underscore in pkgver makes Arch version parsing happy, Yipee!!
source=("${pkgname}-${pkgver}.zip::${url}/archive/refs/tags/${pkgver/_/-}.zip")
sha256sums=('bd9dfcbde0694c5339a27ca385ec67eebe8b890974a2741f7bf0b70bbf4f282d')
provides=("${pkgname}")

package() {
  install -dm 755 "${pkgdir}/usr/share/icons/"

  # When GitHub extracts the zip, the directory name matches the tag name (with dashes)
  cd "${srcdir}/${_pkgname}-${pkgver/_/-}"

  cp -r usr/share/icons/* "${pkgdir}/usr/share/icons/"
}
