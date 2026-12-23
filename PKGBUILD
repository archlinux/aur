# Maintainer: Cristo Cola <hello@argyrolabs.com>
pkgname=textembly
pkgver=0.5.0
pkgrel=1
pkgdesc="Blazing fast plain text editor with an x86-64 assembly file core"
arch=(x86_64)
url="https://github.com/cristocola/textembly"
license=(Apache-2.0)
# FLTK is built here and linked in: release/build-fltk.sh patches four Wayland
# faults that FLTK 1.4.5 has, two of them in copy and paste.
_fltk=1.4.5
depends=(glibc libgcc libstdc++ cairo dbus glib2 libx11 libxcursor libxfixes libxinerama
         libxkbcommon pango wayland)
makedepends=(cmake nasm wayland-protocols)
checkdepends=(python)
optdepends=('xdg-utils: make Textembly the default app with xdg-mime')
replaces=(textembly-window)
conflicts=(textembly-window)
install=textembly.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "https://github.com/fltk/fltk/releases/download/release-$_fltk/fltk-$_fltk-source.tar.bz2")
sha256sums=('195867a4f91a0dd7873487d13bd736862333aa42b4bead44d87263d61473668e'
            'b5a52489b7ffae196db2076adb4c1b18170db0d047f5e93539a382603461564b')

build() {
  sh "$pkgname-$pkgver/release/build-fltk.sh" "$srcdir/fltk-$_fltk" "$srcdir/fltk"
  cd "$pkgname-$pkgver"
  make textembly FLTK_CONFIG="$srcdir/fltk/bin/fltk-config" \
    FLTK_LIBS="$("$srcdir/fltk/bin/fltk-config" --ldstaticflags)"
}

check() {
  cd "$pkgname-$pkgver"
  make check
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 textembly "$pkgdir/usr/bin/textembly"
  install -Dm644 textembly.desktop "$pkgdir/usr/share/applications/textembly.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
