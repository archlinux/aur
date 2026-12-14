# Maintainer: theonegis

pkgname=bilimusic-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='Desktop audio player for Bilibili and local files'
arch=('x86_64')
url='https://github.com/theonegis/BiliMusic'
license=('PolyForm-Noncommercial-1.0.0')
depends=(
  'alsa-lib'
  'fontconfig'
  'freetype2'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-driver'
  'vulkan-icd-loader'
  'wayland'
)
makedepends=('libarchive')
optdepends=(
  'libsecret: read credentials from legacy keyrings'
  'xdg-desktop-portal: native file dialogs'
)
provides=("bilimusic=$pkgver")
conflicts=('bilimusic')
options=('!strip' '!debug' '!emptydirs')
_deb_asset="bilimusic_${pkgver}_linux_amd64.deb"
source=("$url/releases/download/v$pkgver/$_deb_asset")
noextract=("$_deb_asset")
sha256sums=('5c52b113f0fbce46466b591ee58839d19bc2de29da3de538c21bc72b3545d660')

package() {
  cd "$srcdir"
  bsdtar --no-same-owner -xf "$_deb_asset" data.tar.zst
  bsdtar --no-same-owner -xf data.tar.zst -C "$pkgdir"

  install -d "$pkgdir/usr/share/licenses"
  mv "$pkgdir/usr/share/doc/bilimusic" "$pkgdir/usr/share/licenses/$pkgname"
  rmdir "$pkgdir/usr/share/doc"
}
