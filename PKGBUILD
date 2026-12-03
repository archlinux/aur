# Maintainer: Megaguy32 <https://github.com/Megaguy32>
# The prebuilt program from the GitHub release (built on Arch against the current Qt and KDE Frameworks;
# when those bump a soname, the release is rebuilt and pkgrel goes up). Same program as m3ga-panopticon.
pkgname=m3ga-panopticon-bin
_name=m3ga-panopticon
pkgver=0.0.1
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
sha256sums=('21b1ee72611ad142a0c9cb18c6c596c4a7c17c847b8e46a14dfa83043375fba1')

package() {
  # The tarball holds the install tree (usr/...) and the license
  cp -a usr "$pkgdir/usr"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_name/LICENSE"
}
