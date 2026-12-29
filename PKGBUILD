# Maintainer: hzxiaxz <hzxiaxz at gmail dot com>
pkgname=koushi-matrix-bin
_pkgver='0.43.0-beta.7'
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
sha512sums_x86_64=('7f9c15e3f3e7b51d62f459a98c69ed18b30cb752a63c126bc02cca4c69c13c4ec57bccee97762f77f6e5276cf36bace1c97f55407884cf5dcff9f3c6d9da24db')

package() {
  cp -a "$srcdir/data/." "$pkgdir/"
}
