# Maintainer: Fred Mitchell <fred at atomlogik dot de>

pkgname=slit-scan-bin
_pkgname=slit-scan
pkgver=0.4.0
pkgrel=1
pkgdesc="Streaming tunnels of light from images, videos and a camera (binary release)"
arch=('x86_64')
url="https://github.com/flajann2/slit-scan-cpp"
license=('MIT')
# The same shared libraries the source package links against: this is a
# distro binary, not a self-contained one.
depends=('gtkmm-4.0' 'opencv' 'yaml-cpp' 'libzip' 'librsvg' 'ffmpeg' 'freetype2'
         'glibmm-2.68' 'libsigc++-3.0' 'gcc-libs' 'glibc'
         'hicolor-icon-theme')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname" "$_pkgname-git")
options=('!strip' '!debug')
source=("$_pkgname-$pkgver-$pkgrel-$CARCH.tar.zst::$url/releases/download/v$pkgver/$_pkgname-$pkgver-$pkgrel-$CARCH.tar.zst")
sha256sums=('71e62f36df975190f75344042ba145c73d718b31dde16d90c7149d2555d1e06e')

package() {
  cp -a usr "$pkgdir/usr"
}
