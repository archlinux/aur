# Maintainer: robertfoster

pkgname=kodi-addon-visualization-lactea
_addonid=visualization.lactea
pkgver=21.0.3 # renovate: datasource=github-releases depName=M0Rf30/visualization.lactea extractVersion=^v(?<version>.*)$
pkgrel=1
pkgdesc='Lactea visualizer for Kodi: MilkDrop 2/3 and projectM-compatible presets rendered by a pure-Rust engine on wgpu'
arch=(x86_64)
url='https://github.com/M0Rf30/visualization.lactea'
license=('GPL-2.0-or-later')
depends=(
  gcc-libs
  glibc
  lactea
  libgl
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
sha256sums=('7f01d460a5e354ad2131f64a36da0aee96a1e128be61440d3d1136637598a237')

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
