# Maintainer: Nythera Dev <https://github.com/Nythera-Dev>
# nythera-revision: d20fb12516be9a5b3496ae62a941c129d2a94ecd
_pkgname=nythera-files
pkgname=${_pkgname}-git
pkgver=0.5.0
pkgrel=1
pkgdesc='Nythera Files native Wayland file manager'
arch=(x86_64)
url='https://github.com/Nythera-Dev/Nythera-Files'
license=(MIT)
depends=(cairo libglvnd libblake3 xxhash
         'nythera-lib-core-git>=0.9.0-1' libnythera_core.so
         'nythera-lib-config-git>=0.9.0-1' libnythera_config.so
         'nythera-lib-filesystem-git>=0.9.0-1' libnythera_filesystem.so
         'nythera-lib-network-git>=0.9.0-1' libnythera_network.so
         'nythera-lib-discovery-git>=0.9.0-1' libnythera_discovery.so
         'nythera-lib-imaging-git>=0.9.0-1' libnythera_imaging.so
         'nythera-lib-metadata-core-git>=0.9.0-1' libnythera_metadata_core.so
         'nythera-lib-metadata-documents-git>=0.9.0-1' libnythera_metadata_documents.so
         'nythera-lib-metadata-media-git>=0.9.0-1' libnythera_metadata_media.so
         'nythera-lib-metadata-images-git>=0.9.0-1' libnythera_metadata_images.so
         'nythera-lib-theme-git>=0.9.0-1' libnythera_theme.so
         'nythera-lib-gui-git>=0.9.0-1' libnythera_gui.so
         'nythera-lib-widgets-git>=0.9.0-1' libnythera_widgets.so
         'nythera-lib-filedialogs-git>=0.9.0-1' libnythera_filedialogs.so
         desktop-file-utils gdk-pixbuf2 glib2 glibc jemalloc 'libarchive>=3.4.0' libgcc libstdc++
         libxkbcommon polkit shared-mime-info sqlite tomlplusplus wayland xz zlib
         gvfs gvfs-afc gvfs-dnssd gvfs-gphoto2 gvfs-smb gvfs-mtp gvfs-nfs
         udisks2 ffmpeg poppler)
optdepends=(
  'xdg-desktop-portal: use Nythera Files as the native portal file picker'
  '7zip: create and extract password-protected 7z archives'
  'ffmpegthumbnailer: filmstrip borders for video thumbnails'
  'fzf: fuzzy matching and advanced filename search modes'
  'ripgrep: plain-text file content search'
  'ripgrep-all: extracted content search in supported files and archives'
  'pandoc: extended document content search'
)
makedepends=(clang git lld meson ninja pkgconf wayland-protocols)
provides=("${_pkgname}=${pkgver}")
conflicts=("$_pkgname")
options=(!debug)
source=("${_pkgname}::git+${url}.git#branch=testing")
sha256sums=(SKIP)

build() {
  export CC=clang CXX=clang++ CC_LD=lld CXX_LD=lld
  arch-meson "$srcdir/$_pkgname" "$srcdir/build" -Dtests=disabled -Darchives=enabled \
    -Djemalloc=enabled -Dnative_optimizations=false \
    -Dabout_package_version="${epoch:+$epoch:}${pkgver}-${pkgrel}" --libexecdir=lib
  meson compile -C "$srcdir/build"
}

package() {
  meson install -C "$srcdir/build" --no-rebuild --destdir "$pkgdir"
  install -Dm644 "$srcdir/$_pkgname/packaging/arch/dev.nythera.FileManager.desktop" \
    "$pkgdir/usr/share/applications/dev.nythera.FileManager.desktop"
  install -Dm644 "$srcdir/$_pkgname/files-assets/concepts/nythera-files-icon-git.png" \
    "$pkgdir/usr/share/pixmaps/dev.nythera.FileManager.png"
  install -Dm644 "$srcdir/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
