pkgname=giligili-bin
pkgver=0.1.5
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
sha256sums=('e41c28e7d4b2276b103e72f069a1a41a1a5f0245345a47129520f90f0db67a5a')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
