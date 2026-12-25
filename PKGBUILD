# Maintainer: Rinne <aur@rinne.in>

pkgname=whisrs-vulkan-bin
pkgver=0.3.1
pkgrel=1
pkgdesc="Linux-first voice-to-text dictation tool, written in Rust (Vulkan, prebuilt binary)"
arch=('x86_64')
url="https://github.com/y0sif/whisrs"
license=('MIT')
depends=('gcc-libs' 'alsa-lib' 'libxkbcommon' 'vulkan-icd-loader' 'vulkan-driver')
provides=('whisrs')
conflicts=('whisrs' 'whisrs-git')
options=('!strip' '!debug')

_archive="whisrs-vulkan-bin-0.3.1-1-x86_64.pkg.tar.zst"
source_x86_64=("${_archive}::https://github.com/rinnein/auto-aur/releases/download/whisrs/whisrs-vulkan-bin-0.3.1-1-x86_64.pkg.tar.zst")
noextract=("${_archive}")
sha256sums_x86_64=('2ec2f183c51481c09fe97de29c165c39748a732a75cd1cf5496cd1b56b48921e')

package() {
  bsdtar -xf "${srcdir}/${_archive}" -C "${pkgdir}" \
    --exclude .PKGINFO --exclude .BUILDINFO --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
}
