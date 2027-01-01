# Maintainer: Nils Pukropp <contact@narl.io>
pkgname=proton-sift-bin
pkgver=0.1.4
pkgrel=1
pkgdesc="Unofficial app that shows what fills your Proton Drive and cleans it up (binaries)"
arch=('x86_64')
url="https://github.com/narrrl/proton-sift"
_repo="https://github.com/narrrl/proton-sift"
license=('MIT')
depends=('dbus' 'polkit' 'fontconfig' 'libxkbcommon' 'libxkbcommon-x11'
         'libx11' 'libxcursor' 'libxi' 'libxrandr' 'wayland' 'libglvnd'
         'vulkan-icd-loader' 'hicolor-icon-theme' 'xdg-utils' 'ca-certificates'
         'gcc-libs' 'glibc')
optdepends=('gnome-keyring: keep the sign-in over the Secret Service API'
            'kwallet: keep the sign-in over the Secret Service API')
provides=("${pkgname%-bin}=$pkgver")
conflicts=('proton-sift' 'proton-sift-git')
# Upstream ships binaries already built on Ubuntu 24.04; do not rewrite them.
options=('!strip' '!debug')
# The Debian package holds the whole installed tree.
source=("proton-sift_$pkgver-1_amd64.deb::$_repo/releases/download/v$pkgver/proton-sift_$pkgver-1_amd64.deb")
sha256sums=('9f2b1163e75952428275f4c9e36a2255e7b7bc2e48627ce26bf8a9034bfb7d99')

package() {
  bsdtar -xf "$srcdir/data.tar.zst" -C "$pkgdir"
  # Debian's copyright file; the license itself is under /usr/share/licenses.
  rm -f "$pkgdir/usr/share/doc/proton-sift/copyright"
  mv "$pkgdir/usr/share/licenses/proton-sift" "$pkgdir/usr/share/licenses/$pkgname"
}
