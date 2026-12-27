pkgname=giligili-bin
pkgver=0.1.25
pkgrel=1
pkgdesc='A native Bilibili desktop client'
arch=(x86_64)
url='https://giligili.wenmou.top/'
license=(MIT)
depends=(alsa-lib fontconfig freetype2 fribidi glib-networking glib2 glibc gnutls harfbuzz lcms2 'libcrypto.so=4-64' libgcc libglvnd libpulse 'libssl.so=4-64' libstdc++ libva libvdpau libx11 libxcb libxext libxkbcommon libxkbcommon-x11 libxpresent libxrandr libxss mesa openssl vulkan-icd-loader wayland zimg zlib)
provides=("giligili=$pkgver")
conflicts=(giligili)
options=(!strip !debug)
source=("giligili-$pkgver-arch-x64.pkg.tar.zst::https://github.com/mengdehong/GiliGili/releases/download/v$pkgver/giligili-arch-x64.pkg.tar.zst")
sha256sums=('8995c7a7f7272130c742c659a099d03dca84929979317df43ac307ade24ab446')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
