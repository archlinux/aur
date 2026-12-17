# Maintainer: MareDevi <me@maredevi.moe>
# Binary repackage of the official Debian package published in Risuko's APT
# repository (https://dl.risuko.app/apt). Upstream ships no Linux tarball for
# the desktop app; the .deb payload already uses FHS paths (/usr/bin,
# /usr/share/applications, /usr/share/icons, /usr/share/metainfo), so it is
# extracted as-is. To update: raise pkgver, run `updpkgsums`, rebuild .SRCINFO.
# The pool keeps every released version at a fixed URL, so the checksum is the
# only thing that needs refreshing.

pkgname=risuko-bin
pkgver=2.1.0
pkgrel=1
pkgdesc='Multi-protocol download manager built in Rust'
arch=('x86_64' 'aarch64')
url='https://risuko.app/'
license=('MIT')
depends=(
  'glibc' 'gcc-libs'
  'dbus' 'fontconfig'
  'libglvnd' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'wayland'
  'vulkan-icd-loader'
)
optdepends=(
  'xdg-desktop-portal: native file dialogs'
  'gnome-keyring: Secret Service provider for saving Risuko account credentials'
)
provides=('risuko')
conflicts=('risuko')
options=('!strip' '!debug')
makedepends=('libarchive')

source_x86_64=("risuko_${pkgver}_amd64.deb::https://dl.risuko.app/apt/pool/main/r/risuko/risuko_${pkgver}_amd64.deb")
source_aarch64=("risuko_${pkgver}_arm64.deb::https://dl.risuko.app/apt/pool/main/r/risuko/risuko_${pkgver}_arm64.deb")
sha256sums_x86_64=('aeac363336fba0cd7fb2848bcae7f7dba5e73dffacaebd74576d2c7394d1a67c')
sha256sums_aarch64=('afa54d4b4593ce04fbf558e9b68324d2f51a9077a6224cb1a23b3deb1c259d4b')

package() {
  local debarch deb member
  case "$CARCH" in
    x86_64) debarch=amd64 ;;
    aarch64) debarch=arm64 ;;
  esac
  deb="$srcdir/risuko_${pkgver}_${debarch}.deb"

  # The data member's compression has changed across Debian tooling, so pick
  # whichever data.tar.* the archive actually holds.
  member=$(bsdtar -tf "$deb" | grep -m1 '^data\.tar')
  bsdtar -xOf "$deb" "$member" | bsdtar -xf - -C "$pkgdir"
}
