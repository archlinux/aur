# Maintainer: hzxiaxz <hzxiaxz at gmail dot com>
pkgname=koushi-matrix-bin
_pkgver='0.43.0-beta.9'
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
sha512sums_x86_64=('4df9235db21030988a1a591c82202d681360ba505f9936f2d831b6d499291520612bd6abb6ca23bb725a1e7f5612cb049e51034676b9399f80c87a06e097f171')

package() {
  cp -a "$srcdir/data/." "$pkgdir/"
}
