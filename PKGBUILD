# Maintainer: robertfoster

pkgname=kodi-addon-visualization-lactea
_addonid=visualization.lactea
pkgver=21.0.7 # renovate: datasource=github-releases depName=M0Rf30/visualization.lactea extractVersion=^v(?<version>.*)$
pkgrel=2
pkgdesc='Lactea visualizer for Kodi: MilkDrop 2/3 and projectM-compatible presets rendered by a pure-Rust engine on wgpu'
arch=(x86_64)
url='https://github.com/M0Rf30/visualization.lactea'
license=('GPL-2.0-or-later')
depends=(
  glibc
  lactea
  libgcc
  libgl
  libstdc++
)
makedepends=(
  cmake
  kodi-dev
)
optdepends=(
  'projectm-presets-m0rf30-git: preset collection'
  'projectm: preset collection in /usr/share/projectM'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('6ce0629be3432eecce51472cfd1dab85af783dc21a5fcf8bcae2beea6ef01854')

build() {
  cmake -S "${_addonid}-${pkgver}" -B build \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DKodi_DIR=/usr/lib/kodi/cmake \
    -Wno-dev
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build

  install -Dm644 "${_addonid}-${pkgver}/LICENSE.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
