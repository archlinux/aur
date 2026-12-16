pkgname=giligili-bin
pkgver=0.1.18
pkgrel=1
pkgdesc='A native Bilibili desktop client'
arch=(x86_64)
url='https://github.com/mengdehong/GiliGili'
license=(MIT)
depends=(fontconfig glib-networking glib2 glibc 'libcrypto.so=4-64' libgcc libglvnd 'libmpv.so=2-64' 'libssl.so=4-64' libxcb libxkbcommon libxkbcommon-x11 mesa mpv openssl wayland)
provides=("giligili=$pkgver")
conflicts=(giligili)
options=(!strip !debug)
source=("giligili-$pkgver-arch-x64.pkg.tar.zst::$url/releases/download/v$pkgver/giligili-arch-x64.pkg.tar.zst")
sha256sums=('3e72be8ed8a5d4423234cf1646afb524b7b52ee0f411b3735df30501ae3df3f8')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
