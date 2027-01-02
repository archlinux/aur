# The AUR package with the binary of the release. A release fills in the numbers and sha256sums and pushes it (see the aur job in build.yml).
# Maintainer: Bohdan Shtoiko <nojustify.dev@gmail.com>
pkgname=rutawave-qt-bin
# _release is the number of the release with its build: 0.0.7-1 has the tag v0.0.7, 0.0.7-2 the tag v0.0.7-2.
_release=0.0.7-2
pkgver=0.0.7
pkgrel=2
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
source=("$url/releases/download/v${_release%-1}/rutawave-qt-$_release-x86_64.pkg.tar.zst")
noextract=("rutawave-qt-$_release-x86_64.pkg.tar.zst")
sha256sums=('c96e293b5c0742c62299b7cc2bab35ed33908a88ee32951016b1e7f14cf10429')

package() {
  bsdtar -xf "rutawave-qt-$_release-x86_64.pkg.tar.zst" -C "$pkgdir" usr
  mv "$pkgdir/usr/share/licenses/rutawave-qt" "$pkgdir/usr/share/licenses/$pkgname"
}
