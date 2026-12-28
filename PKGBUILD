# Maintainer: dergigi <dergigi@pm.me>
pkgname=feather-desktop-bin
pkgver=0.172.0
pkgrel=1
pkgdesc='Keyboard-driven Nostr client for the desktop'
arch=('x86_64')
url='https://github.com/dergigi/feather-desktop'
license=('MIT')
depends=(openssl glib2 icu wayland qt6-base qt6-declarative qt6-websockets qt6-svg
         qt6-multimedia qt6-multimedia-ffmpeg qt6-imageformats ffmpeg libavif libheif
         imagemagick zxing-cpp md4c libsecp256k1 'nodejs>=24' libsecret)
optdepends=('python: offline translation' 'uv: install the offline translator')
provides=("feather-desktop=$pkgver")
conflicts=('feather-desktop')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/feather-desktop-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('f47b5beaf5052ade3d0d267f24908c25854b37eb3802fbd483878597e0b124db')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
    mv "$pkgdir/usr/share/licenses/feather-desktop" "$pkgdir/usr/share/licenses/$pkgname"
}
