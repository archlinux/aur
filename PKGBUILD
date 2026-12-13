# Maintainer: MareDevi <me@maredevi.moe>
# Binary repackage of the official risuko-cli Debian package published in
# Risuko's APT repository (https://dl.risuko.app/apt). The payload is a single
# statically linked binary, installed by upstream as /usr/bin/risuko-cli
# because the desktop app owns the `risuko` command; this package keeps that
# name, so it can sit next to risuko-bin. To update: raise pkgver, run
# `updpkgsums`, rebuild .SRCINFO. The pool keeps every released version at a
# fixed URL, so the checksum is the only thing that needs refreshing.

pkgname=risuko-cli-bin
pkgver=2.0.3
pkgrel=1
pkgdesc='Command-line client and download engine for Risuko'
arch=('x86_64' 'aarch64')
url='https://risuko.app/'
license=('MIT')
depends=('glibc')
provides=('risuko-cli')
conflicts=('risuko-cli')
options=('!strip' '!debug')
makedepends=('libarchive')

source_x86_64=("risuko-cli_${pkgver}_amd64.deb::https://dl.risuko.app/apt/pool/main/r/risuko-cli/risuko-cli_${pkgver}_amd64.deb")
source_aarch64=("risuko-cli_${pkgver}_arm64.deb::https://dl.risuko.app/apt/pool/main/r/risuko-cli/risuko-cli_${pkgver}_arm64.deb")
sha256sums_x86_64=('71157a440642fc79431b658bd660119f1514ff51c79bf0399315510c0c474914')
sha256sums_aarch64=('f5bf55b1022a1f9146f4e4253be40f5566a5d63d3532d4dca823b7ff543566d4')

package() {
  local debarch deb member
  case "$CARCH" in
    x86_64) debarch=amd64 ;;
    aarch64) debarch=arm64 ;;
  esac
  deb="$srcdir/risuko-cli_${pkgver}_${debarch}.deb"

  # The data member's compression has changed across Debian tooling, so pick
  # whichever data.tar.* the archive actually holds.
  member=$(bsdtar -tf "$deb" | grep -m1 '^data\.tar')
  bsdtar -xOf "$deb" "$member" | bsdtar -xf - -C "$pkgdir"
}
