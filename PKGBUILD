# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>

# pkgver and sha256sums are filled in by .github/workflows/aur.yml for each release.
pkgname=movo-bin
pkgver=0.7.2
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
# The binary is the Arch package the upstream release workflow builds on GitHub Actions
# (archlinux:base-devel, install-tested with pacman -U) and attaches to each release tag.
# shortcut: the asset name bakes in pkgrel 1, as upstream always releases.
source=("movo-$pkgver-1-x86_64.pkg.tar.zst::https://github.com/sachesi/movo/releases/download/v$pkgver/movo-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('3bfca726908e9546ea58a6b4a18824d72b4dfdaaedad50c33c41502ea54838dc')

package() {
  # The artifact is already a complete Arch package; unpack its payload as-is.
  bsdtar -xf "movo-$pkgver-1-x86_64.pkg.tar.zst" -C "$pkgdir" usr
}
