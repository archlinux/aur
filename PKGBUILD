# Maintainer: Jan Cerny <cernyhonza@gmail.com>

pkgname=greycard-bin
pkgver=0.15.0
pkgrel=2
pkgdesc="A raw photo editor with a scene-referred, color-managed pipeline"
arch=('x86_64' 'aarch64')
url="https://greycard.org"
license=('GPL-3.0-or-later')
depends=(
  'fontconfig'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libstdc++'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxrandr'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'vulkan-driver: GPU acceleration for pipeline and AI features'
  'libheif: HEIC/HIF image support'
)
provides=('greycard')
conflicts=('greycard')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/jessolmstead/greycard/releases/download/v${pkgver}/greycard-${pkgver}-x86_64-linux.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/jessolmstead/greycard/releases/download/v${pkgver}/greycard-${pkgver}-aarch64-linux.tar.gz")
sha256sums_x86_64=('5bf1c110538818451bb6125b6f5a182be4349fdadea3d6262a3307fa7f5d4765')
sha256sums_aarch64=('7ab46120344dde0694e2cbc250c85839f3510cfff68ec1592ee778fe1ae2f3a3')

package() {
  cd "greycard-${pkgver}-${CARCH}-linux"

  # Install private binaries and shared libraries
  install -dm755 "${pkgdir}/usr/lib/greycard"
  install -m755 bin/greycard "${pkgdir}/usr/lib/greycard/greycard"
  install -m755 bin/greycard-ui "${pkgdir}/usr/lib/greycard/greycard-ui"
  # libwebgpu_dawn.so is shipped only for x86_64
  install -m755 bin/*.so "${pkgdir}/usr/lib/greycard/"

  # Create symlinks in /usr/bin
  install -dm755 "${pkgdir}/usr/bin"
  ln -s /usr/lib/greycard/greycard "${pkgdir}/usr/bin/greycard"
  ln -s /usr/lib/greycard/greycard-ui "${pkgdir}/usr/bin/greycard-ui"

  # Desktop file
  install -Dm644 share/applications/greycard.desktop "${pkgdir}/usr/share/applications/greycard.desktop"

  # Icons
  install -Dm644 share/icons/hicolor/scalable/apps/greycard.svg \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/greycard.svg"
  install -Dm644 share/icons/hicolor/scalable/mimetypes/application-x-greycard-edit.svg \
    "${pkgdir}/usr/share/icons/hicolor/scalable/mimetypes/application-x-greycard-edit.svg"

  # MIME type definition
  install -Dm644 share/mime/packages/greycard.xml \
    "${pkgdir}/usr/share/mime/packages/greycard.xml"

  # License & documentation
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 THIRD-PARTY-NOTICES "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
