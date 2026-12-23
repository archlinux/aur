# Maintainer: ry2x <45420571+ry2x@users.noreply.github.com>

pkgname=ttf-firple
_pkgname=Firple
pkgver=6.500
pkgrel=1
pkgdesc='Monospaced Japanese programming font combining Fira Code and IBM Plex Sans JP'
arch=('any')
url='https://github.com/negset/Firple'
license=('OFL-1.1')
source=(
  "${pkgname}-${pkgver}.zip::${url}/releases/download/${pkgver}/${_pkgname}.zip"
  "${pkgname}-${pkgver}-LICENSE::${url}/raw/${pkgver}/LICENSE"
)
sha256sums=(
  'cf54226408455938f477a7c4c35f66b564531ad00bc2021d9e3036deebc6b937'
  '4f32b5af8929c42e55f5241af8f52cf66f7b59953005d561d02c25e0a2427b7f'
)

package() {
  install -Dm644 "${srcdir}"/*.ttf -t "${pkgdir}/usr/share/fonts/TTF"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
