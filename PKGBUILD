# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>

# pkgver and sha256sums are filled in by .github/workflows/aur.yml for each release.
pkgname=movo-bin
pkgver=0.7.3
pkgrel=1
pkgdesc='Wayland client for HDRezka (prebuilt)'
arch=('x86_64')
url='https://github.com/sachesi/movo'
license=('GPL-3.0-only')
depends=('fontconfig' 'libpipewire' 'libxkbcommon' 'openh264' 'hicolor-icon-theme' 'gcc-libs' 'glibc')
optdepends=(
  'mpv: optional external player'
  'vulkan-icd-loader: client-side rendering on Wayland'
  'meridian-picture-loader: decode poster images'
)
conflicts=('movo')
provides=('movo')
# The binary is built from the upstream (sachesi/movo) sources by this repo's CI
# (.github/workflows/aur.yml) inside GitHub Actions, uploaded to this repo's release
# and install-tested with pacman -U; then unpacked here as-is. The asset name bakes
# in pkgrel 1, as the CI always releases rev 1. sha256sums is filled in by the same CI.
source=("movo-$pkgver-1-x86_64.pkg.tar.zst::https://github.com/zsh-ncursed/movo-bin/releases/download/v$pkgver/movo-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('f46b2af1e3de60533a250f303bf4aaeb93d91becad2320bba9bd11f2be0ce2e3')

package() {
  # The artifact is already a complete Arch package; unpack its payload as-is.
  bsdtar -xf "movo-$pkgver-1-x86_64.pkg.tar.zst" -C "$pkgdir" usr
}
