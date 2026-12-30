# Maintainer: Rinne <aur@rinne.in>

pkgname=whisrs-vulkan-bin
pkgver=0.3.2
pkgrel=1
pkgdesc="Linux-first voice-to-text dictation tool, written in Rust (Vulkan, prebuilt binary)"
arch=('x86_64')
url="https://github.com/y0sif/whisrs"
license=('MIT')
depends=('gcc-libs' 'alsa-lib' 'libxkbcommon' 'vulkan-icd-loader' 'vulkan-driver')
provides=('whisrs')
conflicts=('whisrs' 'whisrs-git')
options=('!strip' '!debug')

_archive="whisrs-vulkan-bin-0.3.2-1-x86_64.pkg.tar.zst"
source_x86_64=("${_archive}::https://github.com/rinnein/auto-aur/releases/download/whisrs/whisrs-vulkan-bin-0.3.2-1-x86_64.pkg.tar.zst")
noextract=("${_archive}")
sha256sums_x86_64=('6b0ebe44b2966780d4b7df699335b200a3f5a922026ef8e4ab3693f088bdc572')

package() {
  bsdtar -xf "${srcdir}/${_archive}" -C "${pkgdir}" \
    --exclude .PKGINFO --exclude .BUILDINFO --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
}
