# Maintainer: Nythera Dev <https://github.com/Nythera-Dev>
_pkgname=nythera-files
pkgname=${_pkgname}-git
pkgver=0.1.1.r111.gfb6fe106b31a
pkgrel=1
pkgdesc='Nythera Files native Wayland file manager'
arch=(x86_64)
url='https://github.com/Nythera-Dev/Nythera-Files'
license=(MIT)
depends=(libblake3 xxhash 'nythera-lib-git>=0.1.1' 'nythera-lib-git<0.2.0' libnythera_lib.so
         desktop-file-utils gdk-pixbuf2 glib2 glibc jemalloc 'libarchive>=3.4.0' libgcc libstdc++
         libxkbcommon polkit shared-mime-info tomlplusplus wayland xz zlib
         gvfs gvfs-afc gvfs-dnssd gvfs-gphoto2 gvfs-smb gvfs-mtp gvfs-nfs
         udisks2 ffmpeg poppler)
optdepends=(
  '7zip: create and extract password-protected 7z archives'
  'ffmpegthumbnailer: filmstrip borders for video thumbnails'
  'fzf: fuzzy matching and advanced filename search modes'
  'ripgrep: plain-text file content search'
  'ripgrep-all: extracted content search in supported files and archives'
  'pandoc: extended document content search'
)
makedepends=(git meson ninja pkgconf)
provides=("${_pkgname}=${pkgver%%.r*}")
conflicts=("$_pkgname")
options=(!debug)
source=("${_pkgname}::git+${url}.git#branch=testing")
sha256sums=(SKIP)

pkgver() {
  cd "$srcdir/$_pkgname"
  printf '%s.r%s.g%s' "$(cat VERSION)" "$(git rev-list --count HEAD)" "$(git rev-parse --short=12 HEAD)"
}

build() {
  arch-meson "$srcdir/$_pkgname" "$srcdir/build" -Dtests=disabled -Darchives=enabled \
    -Djemalloc=enabled -Dnative_optimizations=false --libexecdir=lib
  meson compile -C "$srcdir/build"
}

package() {
  meson install -C "$srcdir/build" --no-rebuild --destdir "$pkgdir"
  install -Dm644 "$srcdir/$_pkgname/packaging/arch/dev.nythera.FileManager.desktop" \
    "$pkgdir/usr/share/applications/dev.nythera.FileManager.desktop"
  install -Dm644 "$srcdir/$_pkgname/files-assets/concepts/nythera-files-icon.png" \
    "$pkgdir/usr/share/pixmaps/dev.nythera.FileManager.png"
  install -Dm644 "$srcdir/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
