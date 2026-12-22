# Maintainer: n0yd <deehark87 at gmail dot com>
_pkgname=project-avalanche
pkgname=project-avalanche-bin
pkgver=0.4.4
pkgrel=2
pkgdesc='Native Linux port of SSX (2012)'
arch=('x86_64')
url='https://github.com/MnkyArts/ProjectAvalanche'
license=('MIT')
depends=('glibc>=2.39' 'alsa-lib' 'vulkan-driver' 'wayland' 'libx11' 'libxkbcommon' 'xdg-desktop-portal')
optdepends=('pipewire: audio via PipeWire' 'pulseaudio: audio via PulseAudio')
provides=('project-avalanche')
conflicts=('project-avalanche')
source=("${_pkgname}-${pkgver}.tar.gz::https://github.com/MnkyArts/ProjectAvalanche/releases/download/v${pkgver}/ProjectAvalanche-linux-x64.tar.gz")
sha256sums=('0ebe4fb338dead8978ef2e76a4446fa6d6a9e1f2e5214cd0f6247be698138e83')

package() {
  install -dm755 "${pkgdir}/opt/${_pkgname}"
  # Copy the extracted files, not the source archive makepkg links into $srcdir.
  find . -mindepth 1 -maxdepth 1 ! -name "${_pkgname}-${pkgver}.tar.gz" \
    -exec cp -a -t "${pkgdir}/opt/${_pkgname}/" {} +

  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/opt/${_pkgname}/project-avalanche" "${pkgdir}/usr/bin/project-avalanche"
}
