# Maintainer: Veer Pratap Singh <veerpratapsinghkkr@outlook.com>
# Maintainer: Archit Arora <arora.archit19@gmail.com>

pkgname=whats4linux-bin
_pkgname=${pkgname%-bin}
pkgver=0.1.0
pkgrel=1
pkgdesc='Desktop messaging and calling client built with GTK 4 (prebuilt package)'
arch=('x86_64')
url='https://github.com/lugvitc/whats4linux'
license=('AGPL-3.0-or-later')
depends=('gtk4>=1:4.22' 'libjpeg-turbo' 'libayatana-appindicator' 'ffmpeg'
         'hicolor-icon-theme' 'gst-plugin-gtk4' 'gst-plugins-base' 'gst-plugins-good'
         'gst-plugins-bad' 'gst-libav')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("$_pkgname-$pkgver-x86_64.pkg.tar.zst::$url/releases/download/v$pkgver/Whats4Linux-Arch-x86_64.pkg.tar.zst")
sha256sums=('b16a2f88b3a12beb3f4fa2310fdd85787c6c77f5e784ef3fba412d1807ddcc1a')

package() {
  cp -r --no-preserve=ownership "$srcdir/usr" "$pkgdir/"
}
