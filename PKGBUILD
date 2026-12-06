pkgname=giligili-bin
pkgver=0.1.3
pkgrel=1
pkgdesc='A native Bilibili desktop client'
arch=(x86_64)
url='https://github.com/mengdehong/GiliGili'
license=(MIT)
depends=(gcc-libs glib2 glibc libglvnd libxcb libxkbcommon libxkbcommon-x11 mesa mpv openssl wayland)
provides=("giligili=$pkgver")
conflicts=(giligili)
options=(!strip !debug)
source=("giligili-$pkgver-arch-x64.pkg.tar.zst::$url/releases/download/v$pkgver/giligili-arch-x64.pkg.tar.zst")
sha256sums=('f0502a3000e198fe766c4ac370f0d2d968bb65763293a9922d365daf5ed2973e')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
