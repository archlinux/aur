pkgname=giligili-bin
pkgver=0.1.11
pkgrel=1
pkgdesc='A native Bilibili desktop client'
arch=(x86_64)
url='https://github.com/mengdehong/GiliGili'
license=(MIT)
depends=(gcc-libs glib-networking glib2 glibc libglvnd libxcb libxkbcommon libxkbcommon-x11 mesa mpv openssl wayland)
provides=("giligili=$pkgver")
conflicts=(giligili)
options=(!strip !debug)
source=("giligili-$pkgver-arch-x64.pkg.tar.zst::$url/releases/download/v$pkgver/giligili-arch-x64.pkg.tar.zst")
sha256sums=('067045ebd1071ff1b59a75c7ff98b1d77f3d0942b9f1471be882ff55f30e450a')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
