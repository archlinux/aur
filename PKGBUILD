# Maintainer: robertfoster; keshavnrj

pkgname=orion-desktop
pkgver=5.0.0 # renovate: datasource=custom.snapcraft depName=orion-desktop
pkgrel=1
pkgdesc="A powerful, lightweight, fast BitTorrent client, with beautiful user experience and fastest video and audio streaming capabilities"
arch=('x86_64')
url="https://snapcraft.io/orion-desktop"
license=('PROPRIETARY')
options=('!strip')
depends=(
  'alsa-lib'
  'fontconfig'
  'freetype2'
  'libdrm'
  'libglvnd'
  'libpulse'
  'libva'
  'libxcb'
  'openssl'
  'qt6-base'
  'qt6-svg'
  'zlib'
)
makedepends=('squashfs-tools')
sha256sums=('480da092d59cdfef84052b3acb70188d64fcae44aabf316ff4095b93c23b4c03'
            '1104a0d67be19c9c4dfe66605918ab37d950c6e5660f73b3283051871de30b27'
            '71420954985d07f63c8195d5e6ff12c55ac366d99fd3024846bbdc8463af2579'
            '4991a25e728da947d59c31d9a790f2edaf04ae073bd267ea2ffcf519fe12f274')

DLAGENTS+=("snap::${BASH_SOURCE[0]%/*}/snap-dlagent.sh %u %o")
source=("${pkgname}-${pkgver}.squashfs::snap://api.snapcraft.io/v2/snaps/info/orion-desktop"
  snap-dlagent.sh
  "${pkgname}.desktop"
  "${pkgname}.sh"
)

prepare() {
  cd "${srcdir}"

  msg2 "Extraction..."
  unsquashfs ${pkgname}-${pkgver}.squashfs
}

package() {
  cd "${srcdir}"

  mkdir -p "${pkgdir}/opt/"
  cp -R squashfs-root "${pkgdir}/opt/${pkgname}"
  install -Dm755 orion-desktop.sh \
    "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 squashfs-root/meta/gui/icon.png \
    "${pkgdir}/usr/share/pixmaps/${pkgname}.png"
  install -Dm644 "${pkgname}.desktop" \
    "${pkgdir}/usr/share/applications/${pkgname}.desktop"
}
