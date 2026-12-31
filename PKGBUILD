# Maintainer: hzxiaxz <hzxiaxz at gmail dot com>
pkgname=koushi-matrix-bin
_pkgver='0.43.0-beta.8'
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
sha512sums_x86_64=('77dba1fecf496e607a97671d64178b8d07e5d09b15494ebaf8225c77596c2756bcbeb2d59657971f45d7b7cbd3217448ac9f3daa12b507e5969e4a7cfa1ba42b')

package() {
  cp -a "$srcdir/data/." "$pkgdir/"
}
