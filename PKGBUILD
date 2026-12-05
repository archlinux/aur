pkgname=giligili-bin
pkgver=0.1.0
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
sha256sums=('10b03baeaa7fefa1f228beaa2d8fd7bbfbc2c7c1a72bfd663ac5f81c56e006dc')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
