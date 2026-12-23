# Maintainer: n0yd <deehark87 at gmail dot com>
pkgname=gt4-revisited-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='Native reimplementation of Gran Turismo 4 using your own disc image'
arch=('x86_64')
url='https://github.com/matt-pulsipher/GT4-revisited'
license=('MIT')
depends=('glibc' 'gcc-libs' 'zlib' 'hicolor-icon-theme' 'vulkan-icd-loader'
         'libglvnd' 'libx11' 'libxext' 'libxkbcommon')
optdepends=('vulkan-driver: Vulkan rendering'
            'mesa: OpenGL ES rendering on Mesa-supported GPUs'
            'wayland: native Wayland support'
            'libdecor: window decorations on Wayland'
            'libpulse: PulseAudio or PipeWire-Pulse audio'
            'alsa-lib: ALSA audio'
            'pipewire: native PipeWire audio')
provides=('gt4-revisited')
conflicts=('gt4-revisited')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}-${arch[0]}.tar.gz::${url}/releases/download/v${pkgver}/gt4r-linux-${arch[0]}.tar.gz")
sha256sums=('4fdd99e0837a7c1987e7e00d7ee0c088e7c2b71c7d79499452ac035ae4fc670a')

package() {
  cd "${srcdir}/gt4r-v${pkgver}-linux-${arch[0]}"

  install -Dm755 -t "${pkgdir}/usr/bin" bin/gt4r bin/gt4tool
  cp -a --no-preserve=ownership share "${pkgdir}/usr/"
  install -Dm644 share/doc/gt4r/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
