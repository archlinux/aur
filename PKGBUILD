# Maintainer: Martin Kopecký <kopecky@thekrew.app>
pkgname=keycap-bin
pkgver=0.1.0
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
sha256sums=('e310399cc97101a1cbbc83dff5709f060d2642836c4e4f5a2889afe16d35a01c'
            '5a124b5c44057afcd25fc91ea531cf234cae6a7e64534321d444a455ebe79b0b')

package() {
  install -Dm755 "$srcdir/keycap-linux-x64-$pkgver" "$pkgdir/usr/bin/keycap"
  cd "$srcdir/keycap-$pkgver"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/keycap/README.md"
}
