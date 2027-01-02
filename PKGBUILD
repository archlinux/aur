# Maintainer: n0yd <deehark87 at gmail dot com>
pkgname=gt4-rspec-bin
pkgver=1.3.0
_tag=1.3.0
pkgrel=1
pkgdesc='GT4 R-Spec (formerly GT4 SpecII Revisited): native reimplementation of Gran Turismo 4 Spec II, using your own disc image'
arch=('x86_64')
url='https://github.com/sxdot/GT4-SpecII-Revisited'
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
# (gt4-specii-revisited: its name up to 1.1.1)
provides=('gt4-rspec' 'gt4-specii-revisited')
conflicts=('gt4-rspec' 'gt4-specii-revisited' 'gt4-specii-revisited-bin')
replaces=('gt4-specii-revisited-bin')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}-${arch[0]}.tar.gz::${url}/releases/download/v${_tag}/gt4-r-spec-linux-${arch[0]}.tar.gz")
sha256sums=('37d358b9315c5e7fcefe9ba5b94fb196a0b540fd482a568b21eb47e4db898d61')

package() {
  cd "${srcdir}/gt4-specii-v${_tag}-linux-${arch[0]}"

  # Installed under its own names, so it can sit beside gt4-revisited (which owns gt4r and gt4tool).
  install -Dm755 bin/gt4r "${pkgdir}/usr/bin/gt4-rspec"
  install -Dm755 bin/gt4tool "${pkgdir}/usr/bin/gt4tool-rspec"
  # The commands' names up to 1.1.1.
  ln -s gt4-rspec "${pkgdir}/usr/bin/gt4r-specii"
  ln -s gt4tool-rspec "${pkgdir}/usr/bin/gt4tool-specii"

  install -Dm644 share/applications/gt4r.desktop "${pkgdir}/usr/share/applications/gt4-rspec.desktop"
  sed -i -e 's/^Exec=gt4r /Exec=gt4-rspec /' -e 's/^Icon=gt4r$/Icon=gt4-rspec/' \
    "${pkgdir}/usr/share/applications/gt4-rspec.desktop"
  install -Dm644 share/icons/hicolor/1024x1024/apps/gt4r.png \
    "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/gt4-rspec.png"

  install -d "${pkgdir}/usr/share/doc/${pkgname}"
  cp -a --no-preserve=ownership share/doc/gt4r/. "${pkgdir}/usr/share/doc/${pkgname}/"
  install -Dm644 share/doc/gt4r/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
