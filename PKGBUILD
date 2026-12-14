# Maintainer: MareDevi <me@maredevi.moe>
# Binary repackage of the official Debian package published in Risuko's APT
# repository (https://dl.risuko.app/apt). Upstream ships no Linux tarball for
# the desktop app; the .deb payload already uses FHS paths (/usr/bin,
# /usr/share/applications, /usr/share/icons, /usr/share/metainfo), so it is
# extracted as-is. To update: raise pkgver, run `updpkgsums`, rebuild .SRCINFO.
# The pool keeps every released version at a fixed URL, so the checksum is the
# only thing that needs refreshing.

pkgname=risuko-bin
pkgver=2.0.5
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
sha256sums_x86_64=('7463bd55b441da61c4675556e8d239f2f75462f99c2c9d2d621b815354e47902')
sha256sums_aarch64=('c19cab74a2d6441624f9da2c2a549b9d750834a4d2c4e9ddb718e2972144ca76')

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
