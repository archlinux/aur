# Maintainer: Megaguy32 <https://github.com/Megaguy32>
# The prebuilt program from the GitHub release (built on Arch against the current Qt and KDE Frameworks;
# when those bump a soname, the release is rebuilt and pkgrel goes up). Same program as m3ga-panopticon.
pkgname=m3ga-panopticon-bin
_name=m3ga-panopticon
pkgver=0.0.2
pkgrel=1
pkgdesc='Recursive photo overview and pixel-exact viewer for KDE Plasma (prebuilt)'
arch=(x86_64)
url='https://github.com/Megaguy32/m3ga-panopticon'
license=(GPL-3.0-or-later)
depends=(
  qt6-base qt6-declarative qt6-svg
  kirigami kdeclarative qqc2-desktop-style breeze-icons hicolor-icon-theme
  kio kxmlgui kconfig kcoreaddons kiconthemes kcompletion kwidgetsaddons kjobwidgets
)
optdepends=(
  'qt6-imageformats: WebP, TIFF and more image formats'
  'kimageformats: AVIF, HEIF, JPEG XL, PSD, RAW and more image formats'
)
provides=("$_name=$pkgver")
conflicts=("$_name")
source=("$_name-$pkgver-x86_64.tar.zst::$url/releases/download/v$pkgver/$_name-$pkgver-x86_64.tar.zst")
sha256sums=('8d0ab984988c557fc84f8c977a054624c8393300a546fa490425f018be1013d0')

package() {
  # The tarball holds the install tree (usr/...) and the license
  cp -a usr "$pkgdir/usr"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_name/LICENSE"
}
