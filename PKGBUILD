# Maintainer: Martin Kopecký <kopecky@thekrew.app>
pkgname=keycap-bin
pkgver=0.1.2
pkgrel=1
pkgdesc='Hyprland keybinds drawn on a keyboard (GTK4), prebuilt binary'
arch=('x86_64')
url='https://github.com/TheKrewApp/keycap'
license=('BSD-3-Clause')
depends=('glibc' 'gtk4')
optdepends=('hyprland: the binds it shows')
provides=('keycap')
conflicts=('keycap' 'keycap-git')
options=('!debug')   # the release binary is stripped: nothing to put in one

_release="$url/releases/download/v$pkgver"
# The tagged source archive supplies LICENSE and README.md.
source=("keycap-linux-x64-$pkgver::$_release/keycap-linux-x64"
        "keycap-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
noextract=("keycap-linux-x64-$pkgver")
sha256sums=('5503ebe779718d950cd4ba1d1209c0b66cc1ed686a834e72cad423e51eea1aca'
            '8996ca5c461a9fa9fc76b2bf3f6d0721a7281e75bc6f003d3b3d35691a387caa')

package() {
  install -Dm755 "$srcdir/keycap-linux-x64-$pkgver" "$pkgdir/usr/bin/keycap"
  cd "$srcdir/keycap-$pkgver"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/keycap/README.md"
}
