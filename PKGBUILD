# Maintainer: Nythera Dev <https://github.com/Nythera-Dev>
# nythera-revision: 904a3005366de4a44c0aed355dc55e089d42fb9d
pkgbase=nythera-lib-git
pkgname=(
  nythera-lib-core-git
  nythera-lib-config-git
  nythera-lib-filesystem-git
  nythera-lib-network-git
  nythera-lib-discovery-git
  nythera-lib-imaging-git
  nythera-lib-metadata-core-git
  nythera-lib-metadata-documents-git
  nythera-lib-metadata-media-git
  nythera-lib-metadata-images-git
  nythera-lib-theme-git
  nythera-lib-gui-git
  nythera-lib-widgets-git
  nythera-lib-filedialogs-git
)
pkgver=0.9.0
pkgrel=1
pkgdesc='Shared infrastructure for Nythera Shell and Files'
arch=(x86_64)
url='https://github.com/Nythera-Dev/NytheraLib'
license=(MIT Apache-2.0)
# Split package dependencies do not satisfy makepkg's build requirements.
makedepends=(clang lld cmake git 'meson>=1.11' ninja pkgconf stb 'toml11>=4.4' 'toml11<5' wayland-protocols
  libblake3 xxhash exiv2 ffmpeg gdk-pixbuf2 libarchive libxml2 poppler-glib sqlite cairo curl fontconfig
  freetype2 glib2 glibc harfbuzz libgcc libglvnd libjxl librsvg libstdc++ libwebp libxkbcommon md4c
  nlohmann-json pango tomlplusplus wayland zlib)
options=(!debug staticlibs)
source=("nythera-lib::git+${url}.git#branch=testing")
sha256sums=(SKIP)

build() {
  export CC=clang CXX=clang++ CC_LD=lld CXX_LD=lld
  arch-meson "$srcdir/nythera-lib" "$srcdir/build" -Dtests=disabled -Dnative_optimizations=false
  meson compile -C "$srcdir/build"
}

_install_module() {
  local module=$1 pc=$2
  meson install -C "$srcdir/build" --no-rebuild --tags "$module" --destdir "$pkgdir"
  install -Dm644 "$srcdir/build/meson-private/$pc.pc" "$pkgdir/usr/lib/pkgconfig/$pc.pc"
}

package_nythera-lib-core-git() {
  pkgdesc='Nythera core module'
  license=(MIT Apache-2.0 GPL-3.0-only)
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'glib2'
    'nlohmann-json'
  )
  provides=("nythera-lib-core=${pkgver}" 'libnythera_core.so=1-64')
  conflicts=(nythera-lib nythera-lib-git)
  _install_module 'core' 'nythera-core'
}

package_nythera-lib-config-git() {
  pkgdesc='Nythera config module'
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'glib2'
    'tomlplusplus'
    "nythera-lib-core=${pkgver}"
    'libnythera_core.so=1-64'
  )
  provides=("nythera-lib-config=${pkgver}" 'libnythera_config.so=1-64')
  _install_module 'config' 'nythera-config'
}

package_nythera-lib-filesystem-git() {
  pkgdesc='Nythera filesystem module'
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'glib2'
    'libblake3'
    'xxhash'
    "nythera-lib-core=${pkgver}"
    'libnythera_core.so=1-64'
  )
  provides=("nythera-lib-filesystem=${pkgver}" 'libnythera_filesystem.so=2-64')
  _install_module 'filesystem' 'nythera-filesystem'
  install -Dm644 "$srcdir/build/meson-private/nythera-checksum.pc" "$pkgdir/usr/lib/pkgconfig/nythera-checksum.pc"
}

package_nythera-lib-network-git() {
  pkgdesc='Nythera network module'
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'curl'
    "nythera-lib-core=${pkgver}"
    'libnythera_core.so=1-64'
  )
  provides=("nythera-lib-network=${pkgver}" 'libnythera_network.so=1-64')
  _install_module 'network' 'nythera-network'
}

package_nythera-lib-discovery-git() {
  pkgdesc='Nythera discovery module'
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'glib2'
    'libxml2'
    'curl'
    "nythera-lib-core=${pkgver}"
    'libnythera_core.so=1-64'
  )
  provides=("nythera-lib-discovery=${pkgver}" 'libnythera_discovery.so=1-64')
  _install_module 'discovery' 'nythera-discovery'
}

package_nythera-lib-imaging-git() {
  pkgdesc='Nythera imaging module'
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'cairo'
    'librsvg'
    'zlib'
    'libwebp'
    'libjxl'
    'glib2'
    "nythera-lib-core=${pkgver}"
    'libnythera_core.so=1-64'
  )
  provides=("nythera-lib-imaging=${pkgver}" 'libnythera_imaging.so=1-64')
  _install_module 'imaging' 'nythera-imaging'
}

package_nythera-lib-metadata-core-git() {
  pkgdesc='Nythera metadata-core module'
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'glib2'
    'sqlite'
    'nlohmann-json'
    "nythera-lib-core=${pkgver}"
    'libnythera_core.so=1-64'
  )
  provides=("nythera-lib-metadata-core=${pkgver}" 'libnythera_metadata_core.so=1-64')
  _install_module 'metadata_core' 'nythera-metadata-core'
}

package_nythera-lib-metadata-documents-git() {
  pkgdesc='Nythera metadata-documents module'
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'glib2'
    'libarchive'
    'libxml2'
    'poppler-glib'
    "nythera-lib-metadata-core=${pkgver}"
    'libnythera_metadata_core.so=1-64'
  )
  provides=("nythera-lib-metadata-documents=${pkgver}" 'libnythera_metadata_documents.so=1-64')
  _install_module 'metadata_documents' 'nythera-metadata-documents'
}

package_nythera-lib-metadata-media-git() {
  pkgdesc='Nythera metadata-media module'
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'glib2'
    'ffmpeg'
    "nythera-lib-metadata-core=${pkgver}"
    'libnythera_metadata_core.so=1-64'
  )
  provides=("nythera-lib-metadata-media=${pkgver}" 'libnythera_metadata_media.so=1-64')
  _install_module 'metadata_media' 'nythera-metadata-media'
}

package_nythera-lib-metadata-images-git() {
  pkgdesc='Nythera metadata-images module'
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'glib2'
    'exiv2'
    'gdk-pixbuf2'
    "nythera-lib-metadata-core=${pkgver}"
    'libnythera_metadata_core.so=1-64'
  )
  provides=("nythera-lib-metadata-images=${pkgver}" 'libnythera_metadata_images.so=1-64')
  _install_module 'metadata_images' 'nythera-metadata-images'
}

package_nythera-lib-theme-git() {
  pkgdesc='Nythera theme module'
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'glib2'
    'libxkbcommon'
    'tomlplusplus'
    'nlohmann-json'
    "nythera-lib-config=${pkgver}"
    'libnythera_config.so=1-64'
    "nythera-lib-core=${pkgver}"
    'libnythera_core.so=1-64'
    "nythera-lib-filesystem=${pkgver}"
    'libnythera_filesystem.so=2-64'
  )
  provides=("nythera-lib-theme=${pkgver}" 'libnythera_theme.so=2-64')
  _install_module 'theme' 'nythera-theme'
}

package_nythera-lib-gui-git() {
  pkgdesc='Nythera gui module'
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'wayland'
    'libglvnd'
    'cairo'
    'pango'
    'harfbuzz'
    'glib2'
    'freetype2'
    'fontconfig'
    'libxkbcommon'
    "nythera-lib-theme=${pkgver}"
    'libnythera_theme.so=2-64'
    "nythera-lib-imaging=${pkgver}"
    'libnythera_imaging.so=1-64'
    "nythera-lib-core=${pkgver}"
    'libnythera_core.so=1-64'
  )
  provides=("nythera-lib-gui=${pkgver}" 'libnythera_gui.so=2-64')
  _install_module 'gui' 'nythera-gui'
}

package_nythera-lib-widgets-git() {
  pkgdesc='Nythera widgets module'
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'glib2'
    'libxkbcommon'
    'md4c'
    'wayland'
    "nythera-lib-gui=${pkgver}"
    'libnythera_gui.so=2-64'
    "nythera-lib-filesystem=${pkgver}"
    'libnythera_filesystem.so=2-64'
    "nythera-lib-theme=${pkgver}"
    'libnythera_theme.so=2-64'
    "nythera-lib-core=${pkgver}"
    'libnythera_core.so=1-64'
    "nythera-lib-imaging=${pkgver}"
    'libnythera_imaging.so=1-64'
  )
  provides=("nythera-lib-widgets=${pkgver}" 'libnythera_widgets.so=2-64')
  _install_module 'widgets' 'nythera-widgets'
}

package_nythera-lib-filedialogs-git() {
  pkgdesc='Nythera filedialogs module'
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'glib2'
    'libwebp'
    'wayland'
    'libxkbcommon'
    "nythera-lib-widgets=${pkgver}"
    'libnythera_widgets.so=2-64'
    "nythera-lib-filesystem=${pkgver}"
    'libnythera_filesystem.so=2-64'
    "nythera-lib-imaging=${pkgver}"
    'libnythera_imaging.so=1-64'
    "nythera-lib-gui=${pkgver}"
    'libnythera_gui.so=2-64'
    "nythera-lib-theme=${pkgver}"
    'libnythera_theme.so=2-64'
    "nythera-lib-core=${pkgver}"
    'libnythera_core.so=1-64'
  )
  provides=("nythera-lib-filedialogs=${pkgver}" 'libnythera_filedialogs.so=2-64')
  _install_module 'filedialogs' 'nythera-filedialogs'
}
