# Maintainer: Nikos Toutountzoglou <nikos.toutou@protonmail.com>
# Contributor: Guillermo Pérez García <gperezgar@tutanota.com>

pkgname=ttf-manrope
pkgver=6.0.1
pkgrel=1
pkgdesc="An open-source modern sans-serif font family with comprehensive language support"
arch=('any')
url="https://fontsource.org/fonts/manrope"
license=('OFL-1.1-no-RFN')
# Fontsource packages the desktop variant as the upstream variable TTF from
# google/fonts. Pin the google/fonts revision and check the individual files,
# instead of relying on Fontsource's on-demand download build API.
_fontrev="b31870aff700ab7a1d74fa0c6887d95beb9e0037"
source=(
  "Manrope[wght].ttf::https://raw.githubusercontent.com/google/fonts/${_fontrev}/ofl/manrope/Manrope%5Bwght%5D.ttf"
  "OFL.txt::https://raw.githubusercontent.com/google/fonts/${_fontrev}/ofl/manrope/OFL.txt"
)
sha256sums=(
  '3ae11c49db0455a3cc33e37d380f20fdb8c7f8b41dc07625c177e3d87a9d6ae6'
  '58172e0c0fac2cda8a37b348164bb55e44b0e69051e557e92b1d3f6910141f7b'
)

package() {
  install -Dm644 -t "${pkgdir}/usr/share/fonts/${pkgname}" "Manrope[wght].ttf"
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" OFL.txt
}
