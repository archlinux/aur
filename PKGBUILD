# Maintainer: n0yd <deehark87 at gmail dot com>
pkgname=tourist-trophy-rspec-bin
pkgver=1.1.0
pkgrel=1
pkgdesc='Native reimplementation of Tourist Trophy with the R-Spec menu and online battles, using your own disc image'
arch=('x86_64')
url='https://github.com/sxdot/Tourist-Trophy-R-Spec'
license=('MIT')
depends=('glibc' 'gcc-libs' 'curl' 'zlib' 'hicolor-icon-theme' 'vulkan-icd-loader'
         'libglvnd' 'libx11' 'libxext' 'libxkbcommon')
optdepends=('vulkan-driver: Vulkan rendering'
            'mesa: OpenGL ES rendering on Mesa-supported GPUs'
            'wayland: native Wayland support'
            'libdecor: window decorations on Wayland'
            'libpulse: PulseAudio or PipeWire-Pulse audio'
            'alsa-lib: ALSA audio'
            'pipewire: native PipeWire audio')
provides=('tourist-trophy-rspec')
conflicts=('tourist-trophy-rspec')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}-${arch[0]}.tar.gz::${url}/releases/download/v${pkgver}/tt-rspec-linux-${arch[0]}.tar.gz")
sha256sums=('1e1fca84a7011f9bc5b87464226ee49e6ec4d66cf79c23f84a3eac6d76814141')

package() {
  cd "${srcdir}/tt-rspec-${pkgver}-linux-${arch[0]}"

  install -Dm755 bin/ttr "${pkgdir}/usr/bin/ttr"
  install -Dm644 share/applications/ttr.desktop "${pkgdir}/usr/share/applications/ttr.desktop"
  install -Dm644 share/icons/hicolor/1024x1024/apps/ttr.png \
    "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/ttr.png"

  install -d "${pkgdir}/usr/share/doc/${pkgname}"
  cp -a --no-preserve=ownership share/doc/ttr/. docs "${pkgdir}/usr/share/doc/${pkgname}/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
