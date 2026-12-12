# Maintainer: Nythera Dev <https://github.com/Nythera-Dev>
# nythera-revision: d806b92f52e36c7cbce25f158da8a7e01882b384
_pkgname=nythera-lib
pkgname=${_pkgname}-git
pkgver=0.5.0
pkgrel=1
pkgdesc='Shared infrastructure for Nythera Shell and Files'
arch=(x86_64)
url='https://github.com/Nythera-Dev/NytheraLib'
license=(MIT Apache-2.0)
depends=(libblake3 xxhash exiv2 ffmpeg gdk-pixbuf2 libarchive libxml2 poppler-glib sqlite cairo curl fontconfig freetype2 glib2 glibc harfbuzz libgcc libglvnd libjxl
         librsvg libstdc++ libwebp libxkbcommon md4c nlohmann-json pango
         tomlplusplus wayland zlib)
makedepends=(cmake git meson ninja pkgconf stb 'toml11>=4.4' 'toml11<5' wayland-protocols)
provides=("${_pkgname}=${pkgver}" libnythera_lib.so)
conflicts=("$_pkgname")
options=(!debug)
source=("${_pkgname}::git+${url}.git#branch=testing")
sha256sums=(SKIP)

build() {
  arch-meson "$srcdir/$_pkgname" "$srcdir/build" -Dtests=disabled -Dnative_optimizations=false
  meson compile -C "$srcdir/build"
}

package() {
  meson install -C "$srcdir/build" --no-rebuild --destdir "$pkgdir"
}
