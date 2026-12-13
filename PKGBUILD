# Maintainer: MareDevi <me@maredevi.moe>
# Binary repackage of the official Debian package published in Risuko's APT
# repository (https://dl.risuko.app/apt). Upstream ships no Linux tarball for
# the desktop app; the .deb payload already uses FHS paths (/usr/bin,
# /usr/share/applications, /usr/share/icons, /usr/share/metainfo), so it is
# extracted as-is. To update: raise pkgver, run `updpkgsums`, rebuild .SRCINFO.
# The pool keeps every released version at a fixed URL, so the checksum is the
# only thing that needs refreshing.

pkgname=risuko-bin
pkgver=2.0.3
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
sha256sums_x86_64=('2c0e56146e842e62b2609caa036ac69c7223c0ce3076ce49e5350862a08017ff')
sha256sums_aarch64=('3b7ce27ba210eb57dec19ae1accaa29d1ca38cf42e2acc5fa8d76e6eb8ef726b')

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
