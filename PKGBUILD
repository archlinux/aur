# Maintainer: Martin Kopecký <kopecky@thekrew.app>
pkgname=keycap-bin
pkgver=0.1.1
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
sha256sums=('6e581740843cb5e40641e905bb6149a31a3c2a7b79c3ef60789faafd653095e2'
            'ba3f182d6cd56db41e17a08dd7e77a88092f0f2719a13e1ce2455930382b6221')

package() {
  install -Dm755 "$srcdir/keycap-linux-x64-$pkgver" "$pkgdir/usr/bin/keycap"
  cd "$srcdir/keycap-$pkgver"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/keycap/README.md"
}
