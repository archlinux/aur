# Maintainer: Magpiny <magpinyb@proton.me>
# Contributor: Wanjare S. <samuelwanjare@protonmail.com>

pkgname=malama
pkgver=0.4.2
pkgrel=1
pkgdesc="Native Linux chat client for local LLMs — no cloud, no browser, no compromise."
arch=('x86_64')
url="https://magpiny.github.io/malama"
license=('GPL-3.0-or-later')
depends=(
  'wxwidgets-gtk3'
  'sqlite'
  'poppler'
  'libarchive'
  'pugixml'
  'libpng'
  'libjpeg-turbo'
  'spdlog'
  'boost-libs>=1.92.0'
)
makedepends=(
  'cmake'
  'ninja'
  'git'
  'gcc'
  'pkgconf'
  'boost'
  'appstream'
)
optdepends=(
  'ollama: default local LLM inference server'
)
provides=("${pkgname}")
conflicts=("${pkgname}-git")
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/magpiny/malama/archive/refs/tags/v${pkgver}.tar.gz")
# Run `updpkgsums` after tagging v0.4.2 on GitHub (or let CI publish-aur handle it)
sha256sums=('a782c6fdf36199f21ca5beda907f5cc11569c2f9b7ce3bf5e0aaf321f7b0e9e7')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  cmake -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DMALAMA_NATIVE_ARCH=OFF \
    -DBUILD_TESTING=OFF
  cmake --build build --parallel
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  DESTDIR="${pkgdir}" cmake --install build

  # Ensure icon, desktop entry, AppStream metadata and license are in place
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  if [ -f assets/malama.png ]; then
    install -Dm644 assets/malama.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/malama.png"
  fi
  if [ -f assets/malama.svg ]; then
    install -Dm644 assets/malama.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/malama.svg"
  fi
  if [ -f assets/org.magpiny.malama.metainfo.xml ]; then
    install -Dm644 assets/org.magpiny.malama.metainfo.xml "${pkgdir}/usr/share/metainfo/org.magpiny.malama.metainfo.xml"
  fi
}
