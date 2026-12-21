# Maintainer: Nythera Dev <https://github.com/Nythera-Dev>
# nythera-revision: acb032bbeb1f6de3761de35834ee666636434aac
pkgname=nythera-lib-git
pkgver=0.10.0
pkgrel=1
pkgdesc='Shared infrastructure for Nythera Shell, Files and Resonance'
arch=(x86_64)
url='https://github.com/Nythera-Dev/NytheraLib'
license=(MIT Apache-2.0 GPL-3.0-only)
makedepends=(clang lld cmake git 'meson>=1.11' ninja pkgconf stb 'toml11>=4.4' 'toml11<5' wayland-protocols)
depends=(libblake3 xxhash exiv2 ffmpeg gdk-pixbuf2 libarchive libxml2 poppler-glib sqlite cairo curl fontconfig
  freetype2 glib2 glibc harfbuzz libgcc libglvnd libjxl librsvg libstdc++ libwebp libxkbcommon md4c
  nlohmann-json pango tomlplusplus wayland zlib)
provides=(
  "nythera-lib=${pkgver}"
  'libnythera_core.so=1-64'
  'libnythera_config.so=1-64'
  'libnythera_filesystem.so=2-64'
  'libnythera_network.so=1-64'
  'libnythera_discovery.so=1-64'
  'libnythera_imaging.so=1-64'
  'libnythera_metadata_core.so=1-64'
  'libnythera_metadata_documents.so=1-64'
  'libnythera_metadata_media.so=1-64'
  'libnythera_metadata_images.so=1-64'
  'libnythera_theme.so=2-64'
  'libnythera_gui.so=2-64'
  'libnythera_widgets.so=2-64'
  'libnythera_filedialogs.so=2-64'
)
conflicts=(nythera-lib)
options=(!debug staticlibs)
source=("nythera-lib::git+${url}.git#branch=testing")
sha256sums=(SKIP)

build() {
  export CC=clang CXX=clang++ CC_LD=lld CXX_LD=lld
  arch-meson "$srcdir/nythera-lib" "$srcdir/build" -Dtests=disabled -Dnative_optimizations=false
  meson compile -C "$srcdir/build"
}

package() {
  meson install -C "$srcdir/build" --no-rebuild --destdir "$pkgdir"
}
