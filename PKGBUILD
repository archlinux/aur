# Maintainer: n0yd <deehark87 at gmail dot com>
pkgname=gt4-specii-revisited-bin
pkgver=1.0.0rc1
_tag=1.0.0-rc1
pkgrel=1
pkgdesc='Native reimplementation of Gran Turismo 4 with Spec II mod support, using your own disc image'
arch=('x86_64')
url='https://github.com/sxdot/GT4-SpecII-Revisited'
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
provides=('gt4-specii-revisited')
conflicts=('gt4-specii-revisited')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}-${arch[0]}.tar.gz::${url}/releases/download/v${_tag}/gt4r-specii-linux-${arch[0]}.tar.gz")
sha256sums=('bd909c89082a1adb3e77101eb0b76e215f5d55ebb0c448ea844a2f269f620a30')

package() {
  cd "${srcdir}/gt4r-v${_tag}-linux-${arch[0]}"

  # Installed under its own names, so it can sit beside gt4-revisited (which owns gt4r and gt4tool).
  install -Dm755 bin/gt4r "${pkgdir}/usr/bin/gt4r-specii"
  install -Dm755 bin/gt4tool "${pkgdir}/usr/bin/gt4tool-specii"

  install -Dm644 share/applications/gt4r.desktop "${pkgdir}/usr/share/applications/gt4r-specii.desktop"
  sed -i -e 's/^Exec=gt4r /Exec=gt4r-specii /' -e 's/^Icon=gt4r$/Icon=gt4r-specii/' \
    "${pkgdir}/usr/share/applications/gt4r-specii.desktop"
  install -Dm644 share/icons/hicolor/1024x1024/apps/gt4r.png \
    "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/gt4r-specii.png"

  install -d "${pkgdir}/usr/share/doc/${pkgname}"
  cp -a --no-preserve=ownership share/doc/gt4r/. "${pkgdir}/usr/share/doc/${pkgname}/"
  install -Dm644 share/doc/gt4r/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
