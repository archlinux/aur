pkgname=yummywatch-bin
pkgver=0.0.12
pkgrel=1
pkgdesc='Browse the YummyAnime catalog and watch anime with your preferred dub'
arch=('x86_64')
url='https://github.com/vicimpa/yummywatch'
license=('LicenseRef-custom')
depends=('glibc' 'gcc-libs' 'gtk3' 'webkit2gtk-4.1' 'libsoup3'
         'desktop-file-utils' 'hicolor-icon-theme' 'mpv'
         'gst-plugins-good' 'gst-plugins-bad' 'gst-libav')
provides=("yummywatch=$pkgver")
conflicts=('yummywatch')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/linux-x64-yummywatch-$pkgver-1-x86_64.pkg.tar.zst")
noextract=("${source[0]##*/}")
sha256sums=('41aba29284fba31319ea4652d2b3d5f8830d571feb7efd793a404d63778e09f7')

package() {
    bsdtar -xf "$srcdir/${noextract[0]}" -C "$pkgdir" usr
    mv "$pkgdir/usr/share/licenses/yummywatch" "$pkgdir/usr/share/licenses/$pkgname"
}
