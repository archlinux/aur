# Maintainer: Megaguy32 <https://github.com/Megaguy32>
# The prebuilt program from the GitHub release (built on Arch against the current Qt and KDE Frameworks;
# when those bump a soname, the release is rebuilt and pkgrel goes up). Same program as m3ga-panopticon.
pkgname=m3ga-panopticon-bin
_name=m3ga-panopticon
pkgver=0.0.4
pkgrel=1
pkgdesc='Recursive photo overview and pixel-exact viewer for KDE Plasma (prebuilt)'
arch=(x86_64)
url='https://github.com/Megaguy32/m3ga-panopticon'
license=(GPL-3.0-or-later)
depends=(
  qt6-base qt6-declarative qt6-svg pcre2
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
sha256sums=('0f388300bd53bebd11ed03d4cb2c8bc205efa799229f8df1d878739bc296c936')

package() {
  # The tarball holds the install tree (usr/...) and the license
  cp -a usr "$pkgdir/usr"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_name/LICENSE"
}
