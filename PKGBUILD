# Maintainer: Fred Mitchell <fred at atomlogik dot de>

pkgname=slit-scan-bin
_pkgname=slit-scan
pkgver=0.3.0
pkgrel=1
pkgdesc="Streaming tunnels of light from images, videos and a camera (binary release)"
arch=('x86_64')
url="https://github.com/flajann2/slit-scan-cpp"
license=('MIT')
# The same shared libraries the source package links against: this is a
# distro binary, not a self-contained one.
depends=('gtkmm-4.0' 'opencv' 'yaml-cpp' 'libzip' 'ffmpeg' 'freetype2'
         'glibmm-2.68' 'libsigc++-3.0' 'gcc-libs' 'glibc'
         'hicolor-icon-theme')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname" "$_pkgname-git")
options=('!strip' '!debug')
source=("$_pkgname-$pkgver-$pkgrel-$CARCH.tar.zst::$url/releases/download/v$pkgver/$_pkgname-$pkgver-$pkgrel-$CARCH.tar.zst")
sha256sums=('d061dcd1caf028da018f88128535b889fd0cd9f2b11dfc7e856267f86cf46603')

package() {
  cp -a usr "$pkgdir/usr"
}
