# Maintainer: Konstantin Rannev <konstantin d0t rannev at gmail d0t com>

pkgname=netduke32
pkgver=1.3
pkgrel=1
pkgdesc="Advanced Duke Nukem 3D source port with improved multiplayer functionality"
arch=('x86_64')
url="https://voidpoint.io/StrikerTheHedgefox/eduke32-csrefactor"
license=('GPL-2.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++' 'libvpx' 'sdl2' 'flac' 'libvorbis' 'alsa-lib')
makedepends=('mesa' 'glu' 'git')
optdepends=('freepats-general-midi: a free soundfont for music'
            'fluidsynth: alternative midi sequencer'
            'eduke32-shareware-episode: Duke Nukem 3D Demo')
install=${pkgname}.install
options=('!debug')
source=("${pkgname}::git+https://voidpoint.io/StrikerTheHedgefox/eduke32-csrefactor.git#tag=NetDuke32_v${pkgver}"
        "${pkgname}.png"
        "${pkgname}.desktop")
sha256sums=('1abd99c3b30a2bef9833e60858f35adca1af47592fb3a5115495ef6b72186c50'
            '1654ddd36ec513ceb91adac09ecd5986f176612384d897b58cf70385a96882a3'
            'dcd83d9b403cc5fa51a4bd8848c8341009aac0ed1b97b2ed504be2f870e4bbee')

prepare() {
  cd "$srcdir/${pkgname}"

  # fix the == operator bug in libdivide
  sed -i 's|\(return div\.denom\.magic == other\)\.denom\.magic|\1.div\.denom.magic|' \
         source/build/include/libdivide.h
  sed -i 's|\(div\.denom\.more == other\)\.denom\.more|\1.div\.denom.more|' \
         source/build/include/libdivide.h

  # Fix -Werror=format-security
  sed -i 's/LOG_F(INFO, tempbuf);/LOG_F(INFO, "%s", tempbuf);/' \
         source/netduke32/src/net_shared.cpp
}
 
build() {
  cd "$srcdir/${pkgname}"

  # Obtain the short SHA of the tag checkout
  local rev
  rev=$(git rev-parse --short HEAD)

  # add cxxflags, set revision
  make PACKAGE_REPOSITORY=1 VC_REV="$rev" netduke32 #PRETTY_OUTPUT=0
}

package() {
  cd "$srcdir/${pkgname}"

  # install binary
  install -Dm755 netduke32 "$pkgdir/usr/bin/netduke32"

  # Install license
  if [[ -f COPYING ]];
  	then install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  elif [[ -f LICENSE ]];
  	then install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi  

  # Install icon and desktop files
  install -Dm644 "$srcdir/${pkgname}.png" "$pkgdir/usr/share/pixmaps/${pkgname}.png"
  install -Dm644 "$srcdir/${pkgname}.desktop" "$pkgdir/usr/share/applications/${pkgname}.desktop"
}
