# Maintainer: Fabio 'Lolix' Loli <fabio.loli@disroot.org> -> https://github.com/FabioLolix
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Federico Cinelli <cinelli@aur.archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>
# Contributor: Mcder3 <mcder3[at]gmail[dot]com>
# Contributor: MisterFred <mister.fred[at]free[dot]fr>

pkgname=cantata
pkgver=3.5.0
pkgrel=2
pkgdesc="Qt6 graphical client for Music Player Daemon (MPD), nullobsi fork"
arch=(x86_64 i686 aarch64 armv7h)
url="https://github.com/nullobsi/cantata"
license=(GPL-3.0-or-later)
depends=(
    avahi
    ffmpeg
    glibc
    hicolor-icon-theme
    karchive
    kitemviews
    libcddb
    libcdio-paranoia
    libebur128
    libgcc
    libmtp
    libmusicbrainz5
    libstdc++
    media-player-info
    mpg123
    perl
    perl
    qt6-base
    qt6-multimedia
    qt6-svg
    sh
    systemd-libs
    taglib
    #taglib-extras
    udisks2
    zlib
    )
makedepends=(
    git
    cmake
    qt6-tools
    vulkan-headers
    )
optdepends=(
    'perl-uri: Dynamic playlist'
    'mpd: Playback'
    )
source=("cantata-nullobsi::git+https://github.com/nullobsi/cantata.git#tag=v${pkgver}")
sha256sums=('6749737052092d2d058e98d8c7be4dd441ae807354921b62ba55ac89f96a8a03')

build() {
  local _flags=(
    -DBUNDLED_FONTAWESOME=ON
    -DQT_DIR=/usr/lib/cmake/Qt6
    -DCMAKE_INSTALL_LIBEXECDIR=/usr/lib
    -DENABLE_PROXY_CONFIG=ON
  )

  cmake -B build -S "cantata-nullobsi" -Wno-dev \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    "${_flags[@]}"

  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
}
