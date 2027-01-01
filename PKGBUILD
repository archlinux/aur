# Maintainer: Nikos Toutountzoglou <nikos.toutou@protonmail.com>
# Contributor: Guillermo Pérez García <gperezgar@tutanota.com>

pkgname=ttf-manrope
pkgver=6.0.0
pkgrel=1
pkgdesc="An open-source modern sans-serif font family with comprehensive language support"
arch=('any')
url="https://fontsource.org/fonts/manrope"
license=('OFL-1.1-RFN')
# The fontsource download API is the only live distribution channel for
# the packaged desktop zip. Version-pinned zips are deterministic. Since
# the v6 API the package versions are passed as static/variable; the old
# ?version= parameter is ignored and returns an async build status JSON.
source=("${pkgname}-${pkgver}.zip::https://api.fontsource.org/v1/download/manrope?static=${pkgver}&variable=${pkgver}")
sha256sums=('6159806f6bb8dde2cc5abd6361c8ff80c4db38c40babde1d258cfd273e29f077')

package() {
  # Create font directory
  install -dm 755 "${pkgdir}/usr/share/fonts/TTF"

  # Install all TTF files (static instances; the zip also contains
  # variable and woff/woff2 variants under static/ and variable/)
  install -m 644 "${srcdir}/static/"*.ttf "${pkgdir}/usr/share/fonts/TTF/"

  # Install license
  install -Dm 644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
