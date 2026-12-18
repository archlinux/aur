pkgname=giligili-bin
pkgver=0.1.20
pkgrel=1
pkgdesc='A native Bilibili desktop client'
arch=(x86_64)
url='https://giligili.wenmou.top/'
license=(MIT)
depends=(fontconfig glib-networking glib2 glibc 'libcrypto.so=4-64' libgcc libglvnd 'libmpv.so=2-64' 'libssl.so=4-64' libxcb libxkbcommon libxkbcommon-x11 mesa mpv openssl wayland)
provides=("giligili=$pkgver")
conflicts=(giligili)
options=(!strip !debug)
source=("giligili-$pkgver-arch-x64.pkg.tar.zst::https://github.com/mengdehong/GiliGili/releases/download/v$pkgver/giligili-arch-x64.pkg.tar.zst")
sha256sums=('9fe86bd8e0add5225ea5368445dc06854db44f7876ba45a3696ccfa46c51de46')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
