# Maintainer: MemerGamer <https://github.com/MemerGamer>
pkgname=oxideshelf-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Desktop launcher for Oxideshelf, a curated catalog of Rust alternatives to Microsoft apps on Linux"
arch=('x86_64')
url="https://github.com/MemerGamer/oxideshelf"
license=('MIT')
depends=(
  'fontconfig'
  'gcc-libs'
  'glib2'
  'glibc'
  'libglvnd'
  'libx11'
  'libxcb'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
  'xdg-utils'
)
provides=('oxideshelf')
conflicts=('oxideshelf')
options=('!strip' '!debug')
source=("https://github.com/MemerGamer/oxideshelf/releases/download/v${pkgver}/oxideshelf-${pkgver}-x86_64.tar.gz")
sha256sums=('d493ec0ed451b74f69c4ccfdee00eb0e7eb62d23825686d0ffaf283c35de3322')

package() {
  cd "oxideshelf-${pkgver}-x86_64"

  install -Dm755 bin/oxideshelf "${pkgdir}/usr/bin/oxideshelf"
  install -Dm644 share/applications/io.github.memergamer.oxideshelf.desktop "${pkgdir}/usr/share/applications/io.github.memergamer.oxideshelf.desktop"
  install -Dm644 share/metainfo/io.github.memergamer.oxideshelf.metainfo.xml \
    "${pkgdir}/usr/share/metainfo/io.github.memergamer.oxideshelf.metainfo.xml"

  for size in 48x48 128x128 256x256; do
    install -Dm644 "share/icons/hicolor/${size}/apps/io.github.memergamer.oxideshelf.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}/apps/io.github.memergamer.oxideshelf.png"
  done
  install -Dm644 share/icons/hicolor/scalable/apps/io.github.memergamer.oxideshelf.svg \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/io.github.memergamer.oxideshelf.svg"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 THIRD-PARTY-LICENSES.txt "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-LICENSES.txt"
}
