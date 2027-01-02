# Maintainer: Daniel Albers <daniel@lbe.rs>

pkgname=noctalia-plugin-wayriety
pkgver=0.1.0
pkgrel=1
pkgdesc='Native Noctalia 5.8+ Luau shell plugin for the Wayriety wallpaper daemon'
arch=('any')
url='https://github.com/AlD/noctalia-plugin-wayriety'
license=('GPL-3.0-only')
install=noctalia-plugin-wayriety.install
depends=(
  'noctalia>=5.8.0'
  'wayriety'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('5f19bb1eac8616b693eff664e1ff082d69ef8eca88f70524a13d13e000b3ab9775a510fc1f5d3dbeada0ccb364886840c4fe7cb813de15a57078d3fa211e8560')

check() {
  cd "${pkgname}-${pkgver}"
  noctalia plugins lint .
}

package() {
  cd "${pkgname}-${pkgver}"

  install -Dm644 catalog.toml \
    "${pkgdir}/usr/share/noctalia-plugin-wayriety/catalog.toml"
  install -dm755 "${pkgdir}/usr/share/noctalia-plugin-wayriety/wayriety"
  cp -a wayriety/. "${pkgdir}/usr/share/noctalia-plugin-wayriety/wayriety/"

  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
