# Maintainer: hzxiaxz <hzxiaxz at gmail dot com>
pkgname=koushi-matrix-bin
_pkgver='0.43.0-beta.10'
# Attach the prerelease suffix so vercmp sorts the beta below the final version.
pkgver=${_pkgver/-/}
pkgrel=1
pkgdesc='Koushi — a Matrix desktop client'
arch=(x86_64)
url='https://github.com/shinaoka/koushi-matrix'
license=('MIT OR Apache-2.0')
depends=('alsa-lib' 'dbus' 'fontconfig' 'glibc' 'hicolor-icon-theme' 'libx11' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'openssl' 'org.freedesktop.secrets' 'vulkan-icd-loader' 'wayland' 'xdg-utils' 'zstd' 'libgcc')
provides=(koushi-desktop koushi-matrix)
conflicts=(koushi-desktop koushi-matrix)
options=(!strip !debug)
source_x86_64=("Koushi_${_pkgver}_x86_64.tar.gz::$url/releases/download/v${_pkgver}/Koushi-linux-x64-pacman.tar.gz")
sha512sums_x86_64=('19f00d1bdf0e13febc1b13984c18fe52ca00e8338c3902e4a0bc185f6997cff09a2533efab3a936ba411f9bde9941384d8bbe5383f1b530fdb62724dfa7117f9')

package() {
  cp -a "$srcdir/data/." "$pkgdir/"
}
