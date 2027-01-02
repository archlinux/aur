# Maintainer: Daniel Albers <daniel@lbe.rs>

pkgname=noctalia-plugin-wayriety-git
pkgver=0.1.0.r0.g424ca49
pkgrel=1
pkgdesc='Native Noctalia 5.8+ Luau shell plugin for the Wayriety wallpaper daemon'
arch=('any')
url='https://github.com/AlD/noctalia-plugin-wayriety'
license=('GPL-3.0-only')
provides=('noctalia-plugin-wayriety')
conflicts=('noctalia-plugin-wayriety')
install=noctalia-plugin-wayriety.install
depends=(
  'noctalia>=5.8.0'
  'wayriety'
)
makedepends=(
  'git'
)
source=("noctalia-plugin-wayriety::git+https://github.com/AlD/noctalia-plugin-wayriety.git")
b2sums=('SKIP')

pkgver() {
  cd noctalia-plugin-wayriety
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

check() {
  cd noctalia-plugin-wayriety
  noctalia plugins lint .
}

package() {
  cd noctalia-plugin-wayriety

  install -Dm644 catalog.toml \
    "${pkgdir}/usr/share/noctalia-plugin-wayriety/catalog.toml"
  install -dm755 "${pkgdir}/usr/share/noctalia-plugin-wayriety/wayriety"
  cp -a wayriety/. "${pkgdir}/usr/share/noctalia-plugin-wayriety/wayriety/"

  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
