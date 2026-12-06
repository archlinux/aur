# Maintainer: Your Name <you@example.com>
pkgname=clash-nyanpasu-nightly-bin
pkgver=2.0.2+alpha.b847dda
pkgrel=1
epoch=1
pkgdesc="Clash Nyanpasu Dev"
arch=('x86_64')
url="https://github.com/libnyanpasu/clash-nyanpasu"
license=('custom')
provides=('clash-nyanpasu')
conflicts=(clash-nyanpasu-git clash-nyanpasu-appimage clash-nyanpasu clash-nyanpasu-bin mihomo)
options=(!strip)

source_x86_64=("Clash.Nyanpasu_2.0.2+alpha.b847dda_amd64.deb::https://github.com/libnyanpasu/clash-nyanpasu/releases/download/pre-release/Clash.Nyanpasu_2.0.2%2Balpha.b847dda_amd64.deb")
sha256sums_x86_64=('5154d3eefae140ad3c77bc4ed09f5cd9d8c2b30cc652ddac7e7b5152daa8ff2e')

package() {
  local deb
  deb=$(find "$srcdir" -maxdepth 1 -name '*.deb' | head -n1)
  bsdtar -xf "$deb" data.tar.*
  bsdtar -xf data.tar.* -C "$pkgdir"
}
