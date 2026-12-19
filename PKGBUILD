# Maintainer: Rinne <aur@rinne.in>

pkgname=whisrs-vulkan-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Linux-first voice-to-text dictation tool, written in Rust (Vulkan, prebuilt binary)"
arch=('x86_64')
url="https://github.com/y0sif/whisrs"
license=('MIT')
depends=('gcc-libs' 'alsa-lib' 'libxkbcommon' 'vulkan-icd-loader' 'vulkan-driver')
provides=('whisrs')
conflicts=('whisrs' 'whisrs-git')
options=('!strip' '!debug')

_archive="whisrs-vulkan-bin-0.3.0-1-x86_64.pkg.tar.zst"
source_x86_64=("${_archive}::https://github.com/rinnein/auto-aur/releases/download/whisrs/whisrs-vulkan-bin-0.3.0-1-x86_64.pkg.tar.zst")
noextract=("${_archive}")
sha256sums_x86_64=('db2d06d0e44c69efe6ddd182f548299d9c6fc417c9c314df68b70f6501c79e01')

package() {
  bsdtar -xf "${srcdir}/${_archive}" -C "${pkgdir}" \
    --exclude .PKGINFO --exclude .BUILDINFO --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
}
