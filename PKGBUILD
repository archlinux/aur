# The AUR package with the binary of the release. A release fills in pkgver and sha256sums and pushes it (see the aur job in build.yml).
# Maintainer: Bohdan Shtoiko <nojustify.dev@gmail.com>
pkgname=rutawave-qt-bin
pkgver=0.0.5
pkgrel=1
pkgdesc='Native Qt client for YouTube Music with a Plasma widget (prebuilt)'
arch=(x86_64)
url='https://github.com/NoJustify/ruta-wave-qt'
license=(MIT)
depends=(glibc hicolor-icon-theme libgcc libstdc++ "qt6-base>=6.12" "qt6-declarative>=6.12" qt6-svg qt6-wayland qt6-webchannel qt6-webengine)
optdepends=('chromium: signing in; Chrome, Brave, Edge or Vivaldi work too'
            'plasma-workspace: the Plasma widget')
provides=("rutawave-qt=$pkgver")
conflicts=(rutawave-qt)
options=(!strip !debug)
source=("$url/releases/download/v$pkgver/rutawave-qt-$pkgver-1-x86_64.pkg.tar.zst")
noextract=("rutawave-qt-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('af7f67d8b5836913be35a237a26f76b9ace08dece45dedf235be988a3c8bcc18')

package() {
  bsdtar -xf "rutawave-qt-$pkgver-1-x86_64.pkg.tar.zst" -C "$pkgdir" usr
  mv "$pkgdir/usr/share/licenses/rutawave-qt" "$pkgdir/usr/share/licenses/$pkgname"
}
