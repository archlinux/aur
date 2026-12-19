pkgname=giligili-bin
pkgver=0.1.22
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
sha256sums=('409b0a780a290a684ba934d191fc464237d575b063ee40f487fe0a48ad9a44a2')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
