# Maintainer: 0x7C2f <https://github.com/0x7C2f>
pkgname=bloodshell-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Minimal native GPU terminal emulator written in Blood (prebuilt binary)"
arch=('x86_64')
url="https://github.com/0x7C2f/bloodshell"
license=('MIT')
depends=(
  'wgpu-native>=29'
  'wayland'
  'libxcb'
  'libxkbcommon'
  'freetype2'
  'harfbuzz'
  'fontconfig'
  'vulkan-icd-loader'
)
provides=('bloodshell')
conflicts=('bloodshell' 'bloodshell-git')
source=("https://github.com/0x7C2f/bloodshell/releases/download/v${pkgver}/bloodshell-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('c564e522a64185e6e5544c24c8530a5d0e8e432023cad3d07f8be6f5d79239dc')

package() {
  local dir="${srcdir}/bloodshell-${pkgver}-linux-x86_64"
  install -Dm755 "${dir}/bs" "${pkgdir}/usr/bin/bs"
  ln -s bs "${pkgdir}/usr/bin/bloodshell"
  install -Dm644 "${dir}/bloodshell.desktop" "${pkgdir}/usr/share/applications/bloodshell.desktop"
  install -Dm644 "${dir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${dir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
