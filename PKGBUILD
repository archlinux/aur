pkgname=giligili-bin
pkgver=0.1.8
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
sha256sums=('d225a5969fbcf84eff481c06cf80feeed126a6c325eee888012a5e3a40290f12')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
