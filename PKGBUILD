# Maintainer: hzxiaxz <hzxiaxz at gmail dot com>
pkgname=koushi-matrix-bin
_pkgver='0.43.0-beta.6'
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
sha512sums_x86_64=('e5a9187a9311e79b2f8140917d082547cc99916da8a0cb6fba4913098d6ad69e26b978e44e8bd2358d10c2ccb913456f583eea1101af01294c291c58000e122d')

package() {
  cp -a "$srcdir/data/." "$pkgdir/"
}
