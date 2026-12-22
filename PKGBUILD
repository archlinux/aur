# skwir's Arch packages as a release built and checked them, for the AUR
# (ADR-040, ADR-041 amended 2026-11-28): the packages ../PKGBUILD makes,
# which `just release-build` builds on Arch and uploads with the release,
# unpacked as they are, nothing compiled. Each is named with -bin and
# stands for the release's, with its dependencies, which release-tools-check
# compares. They hold while the libraries Arch had at the release keep
# their sonames (libpoppler-glib.so.8, libarchive.so.13, libheif.so.1,
# GStreamer 1.0, libdjvulibre.so.21), as any of the AUR's: one that moves
# asks for a release. makepkg downloads every package of the base. Of the
# packages merged into another or renamed, which ../PKGBUILD makes again,
# empty, to be updated, those skwir-bin had a -bin twin of
# (tools/package/packages' `merged`, `bin`: skwir-minimal-bin, which
# skwir-base-bin is since 0.9.2) are made again too, the release's empty
# one unpacked; the others it never had, one package until the split,
# whose update took their files along.
# `just aur-prepare <tag>` fills their checksums, the release's own;
# `just aur-publish <tag>` pushes it (docs/RELEASING.md).
# Maintainer: venator <venator at tutamail dot com>

pkgbase=skwir-bin
pkgname=(
  skwir-base-bin skwir-documents-bin skwir-media-bin
  skwir-maps-models-bin skwir-remote-bin skwir-tools-bin
  skwir-print-bin skwir-heif-bin skwir-tree-sitter-bin
  skwir-wasm-bin skwir-poppler-bin skwir-mupdf-bin skwir-bin
  skwir-full-bin skwir-minimal-bin
)
pkgver=0.11.0
pkgrel=1
pkgdesc='An augmented file manager, for humans and agents (the release build)'
arch=('x86_64')
url='https://skwir.org'
_repo='https://github.com/skwir-org/skwir'
license=('Apache-2.0')
# The release's packages are its PKGBUILD's, of this revision.
_rel=1
# Their programs and libraries as the release built and checked them.
options=('!strip' '!debug')
# Each package of the release, kept as it is: unpacked into its own
# package below, never all into one folder.
source=()
noextract=()
for _package in "${pkgname[@]%-bin}"; do
  source+=("$_package-$pkgver-$_rel-x86_64.pkg.tar.zst::$_repo/releases/download/v$pkgver/$_package-$pkgver-$_rel-x86_64.pkg.tar.zst")
  noextract+=("$_package-$pkgver-$_rel-x86_64.pkg.tar.zst")
done
unset _package
# Filled by aur-prepare with the release's.
sha256sums=('4a629424310b6347717c29d955757f98ddd023121facfe6caa462eab592d47b8' '643f26c1e87f49a0cbb17fec0e680d4a09efa8a79d41f557bbf2c2062ae6a7a3' '89b63f20db67e8bf5f85a16952eaa8df7a28065d178e9fdc2a6fc4739963fd1e' 'fec3e7e8342751c59ef1e487391fe01352de041b4856b079c4431b7e4f897eb9' '0724f20694d572913b578d81cb3fb4eb38c3232bcba73cedbf780f232daa43db' '5ea0dea7dc805c53fd53f10defb507ca0d89cfea2805589a37ca265e7a8a6172' '189797021db72814adf65108eb19608aaa84eeb516664eb465926d7827bf94cd' '0524c79523b15a5f23b2d8336cff7089e666631b26681e7b26e92934e85f0efd' '5b3aab320aebbf0ee12c4eea454e4fc3214f533ad08b39b3e51ca4df14c51884' '366bf49dd508dcd68b2cce29c6c3495a86694e6b3863e3eaf851e9576a230a9c' 'd9911d0723e353329523779fcb22dbf6834f01c14db181b3d2e2aad06ce6a5e2' 'd9049e21e1d6b90e92e8092ba92694f5e75485c9b73976b9d4c121406e55c813' '3cb13c9b3ac78c753bee7ffbbd45841038397651060d5ed11ffce67e95545808' '7cfb1ffefe7466abafdf0398bad884b0eebb3e15ca853cd7462afd1babb133a3' '520b97fa7f3197e198d141793994fce5b5b10a050b869ba46bf0daba7ea053b9')

# The files of the release's package `$1`, without pacman's own records.
_unpack() {
  bsdtar -xf "$srcdir/$1-$pkgver-$_rel-x86_64.pkg.tar.zst" -C "$pkgdir" \
    --exclude .PKGINFO --exclude .BUILDINFO --exclude .MTREE --exclude .INSTALL
}

package_skwir-base-bin() {
  provides=("skwir-base=$pkgver")
  # skwir-minimal-bin up to 0.9.1, which provides skwir-minimal at its
  # version, renamed: the one made below holds nothing, and is not
  # replaced (a repository of these holds it too).
  conflicts=('skwir-base' 'skwir-minimal<0.9.2')
  replaces=('skwir-minimal-bin<0.9.2')
  pkgdesc='An augmented file manager, for humans and agents: the program alone'
  # What its programs link, and what skwir opens at run time (the Vulkan
  # loader and a driver for it, fontconfig).
  depends=(
    'libgcc' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'sqlite'
    'fontconfig' 'vulkan-icd-loader' 'vulkan-driver' 'libarchive'
  )
  optdepends=(
    'skwir-bin: every feature that shows with nothing added'
    'bubblewrap: LibreOffice, ImageMagick and thumbnailers run isolated'
    'imagemagick: pictures no thumbnailer draws'
    'ffmpeg: still frames of films'
    'plocate: instant name searches over whole disks'
    'udisks2: unmounting volumes from the sidebar'
    "inter-font: skwir's own interface font, when chosen"
    "ttf-jetbrains-mono: skwir's own code font, when chosen"
  )
  _unpack skwir-base
}

package_skwir-documents-bin() {
  provides=("skwir-documents=$pkgver")
  conflicts=('skwir-documents' 'skwir-mermaid<0.7.3' 'skwir-math<0.7.3')
  pkgdesc="skwir's documents and reading: PDFs through PDFium, DjVu, Mermaid diagrams and formulas"
  depends=("skwir-base-bin=$pkgver" "skwir-print-bin=$pkgver" 'libgcc' 'glibc' 'djvulibre')
  optdepends=(
    'libreoffice-fresh: office documents shown as pages'
    'pandoc-cli: text documents read by Pandoc'
  )
  # skwir's own, PDFium's, the DjVuLibre reader's (a program linking
  # DjVuLibre, GPL v2 or later, with code under Apache-2.0 is under the
  # GPL v3, ADR-061) and KaTeX's fonts', which the formulas' helper
  # carries.
  license=('Apache-2.0' 'BSD-3-Clause' 'GPL-3.0-only' 'OFL-1.1')
  _unpack skwir-documents
}

package_skwir-media-bin() {
  provides=("skwir-media=$pkgver")
  conflicts=('skwir-media')
  pkgdesc="skwir's audio and video player, through GStreamer"
  # Its probe asks for GStreamer's playback (base); good and libav play
  # most files. The bad and ugly sets, for the rest, are skwir-full's:
  # the player says when a file needs them (ADR-041 amended).
  depends=(
    "skwir-base-bin=$pkgver" 'libgcc' 'glibc' 'gstreamer'
    'gst-plugins-base-libs' 'gst-plugins-base' 'gst-plugins-good'
    'gst-libav'
  )
  optdepends=(
    'gst-plugins-bad: more audio and video formats'
    'gst-plugins-ugly: more audio and video formats'
  )
  _unpack skwir-media
}

package_skwir-maps-models-bin() {
  provides=("skwir-maps-models=$pkgver")
  conflicts=('skwir-maps-models')
  pkgdesc="skwir's 3D models, drawings and G-code drawn in its previews"
  depends=("skwir-base-bin=$pkgver" 'libgcc' 'glibc')
  optdepends=('perl-image-exiftool: writing and removing pictures locations')
  # The STEP reader the model helper is built with (ogeom) is under the
  # LGPL 2.1.
  license=('Apache-2.0' 'LGPL-2.1-only')
  _unpack skwir-maps-models
}

package_skwir-remote-bin() {
  provides=("skwir-remote=$pkgver")
  conflicts=('skwir-remote')
  pkgdesc="skwir's remote folders, through sshfs and GVfs, and the phones KDE holds"
  # What remote folders mount through (ADR-077): sshfs for sftp://, GVfs
  # for SMB and the other addresses, and the FUSE the phone helper needs.
  depends=("skwir-base-bin=$pkgver" 'libgcc' 'glibc' 'fuse3' 'sshfs' 'gvfs' 'gvfs-smb')
  optdepends=(
    'rclone: opening rclone remotes, s3:// and servers that ask a password'
    'gvfs-mtp: phones over MTP'
    'gvfs-gphoto2: cameras'
    'gvfs-afc: iPhones'
    'gvfs-nfs: NFS shares through GVfs'
    'kio-fuse: smb://, dav:// and ftp:// through KIO on KDE Plasma'
    'rsync: copies to and from sftp servers in batches'
    'avahi: servers nearby, a NAS or a Mac'
    'wsdd: Windows PCs nearby'
  )
  _unpack skwir-remote
}

package_skwir-tools-bin() {
  provides=("skwir-tools=$pkgver")
  conflicts=('skwir-tools')
  pkgdesc="skwir's tools: Git's state and histories beside the files"
  depends=("skwir-base-bin=$pkgver" "skwir-print-bin=$pkgver" 'libgcc' 'glibc')
  _unpack skwir-tools
}

package_skwir-print-bin() {
  provides=("skwir-print=$pkgver")
  conflicts=('skwir-print')
  pkgdesc="skwir's printing, booklets and Smaller copies"
  depends=("skwir-base-bin=$pkgver" 'libgcc' 'glibc')
  _unpack skwir-print
}

package_skwir-heif-bin() {
  provides=("skwir-heif=$pkgver")
  conflicts=('skwir-heif')
  pkgdesc='HEIC and AVIF pictures read by libheif for skwir'
  depends=("skwir-base-bin=$pkgver" 'libgcc' 'glibc' 'libheif')
  _unpack skwir-heif
}

package_skwir-tree-sitter-bin() {
  provides=("skwir-tree-sitter=$pkgver")
  conflicts=('skwir-tree-sitter')
  pkgdesc='Code colored in skwir by the tree-sitter grammars editors installed'
  depends=("skwir-base-bin=$pkgver" 'libgcc' 'glibc')
  _unpack skwir-tree-sitter
}

package_skwir-wasm-bin() {
  provides=("skwir-wasm=$pkgver")
  conflicts=('skwir-wasm')
  pkgdesc="skwir's plugins from outside that run as WebAssembly modules"
  depends=("skwir-base-bin=$pkgver" 'libgcc' 'glibc')
  _unpack skwir-wasm
}

package_skwir-poppler-bin() {
  provides=("skwir-poppler=$pkgver")
  conflicts=('skwir-poppler')
  pkgdesc="skwir's PDF reader through Poppler"
  depends=("skwir-base-bin=$pkgver" 'libgcc' 'glibc' 'poppler-glib' 'cairo' 'glib2')
  # skwir's code, linking Poppler (GPL v2 or v3, ADR-042).
  license=('GPL-3.0-only')
  _unpack skwir-poppler
}

package_skwir-mupdf-bin() {
  provides=("skwir-mupdf=$pkgver")
  conflicts=('skwir-mupdf')
  pkgdesc="skwir's MuPDF engine: PDFs, and books laid out into pages"
  depends=("skwir-base-bin=$pkgver" 'libgcc' 'glibc')
  # skwir's code, linking MuPDF (ADR-014).
  license=('AGPL-3.0-or-later')
  _unpack skwir-mupdf
}

package_skwir-bin() {
  provides=("skwir=$pkgver")
  conflicts=('skwir')
  # Every feature that shows with nothing added (ADR-041 amended): a
  # package holding only its licence, depending on its tier's packages.
  depends=(
    "skwir-base-bin=$pkgver" "skwir-documents-bin=$pkgver"
    "skwir-media-bin=$pkgver" "skwir-maps-models-bin=$pkgver"
    "skwir-remote-bin=$pkgver" "skwir-tools-bin=$pkgver"
    "skwir-print-bin=$pkgver" "skwir-heif-bin=$pkgver"
    "skwir-tree-sitter-bin=$pkgver"
  )
  optdepends=(
    'skwird: name searches answered from an index kept current'
    'skwir-full-bin: the other PDF engines, WebAssembly plugins, more audio and video formats'
  )
  _unpack skwir
}

package_skwir-full-bin() {
  provides=("skwir-full=$pkgver")
  conflicts=('skwir-full')
  pkgdesc='An augmented file manager, for humans and agents, with everything it can use'
  depends=(
    "skwir-bin=$pkgver" "skwir-wasm-bin=$pkgver" "skwir-poppler-bin=$pkgver"
    "skwir-mupdf-bin=$pkgver" 'gst-plugins-bad' 'gst-plugins-ugly'
  )
  optdepends=('skwird: name searches answered from an index kept current')
  _unpack skwir-full
}

# skwir-base-bin's name up to 0.9.1, the release's empty skwir-minimal:
# an AUR helper updates it to this and brings skwir-base-bin in the same
# transaction, which takes its files; it asks skwir-base-bin from below
# alone, as ../PKGBUILD's does. It may install skwir-base-bin as a
# dependency of it: marked as installed explicitly (`pacman -D
# --asexplicit skwir-base-bin`), it stays when this is removed with what
# it needed (`pacman -Rs`), and a sweep of orphans leaves it. Its pkgdesc
# says so, and so does pacman as it is installed or updated from the
# package that held the program: by an install file of its own
# (skwir-minimal-bin.install, beside this PKGBUILD, which aur.py
# publishes with it), as _unpack leaves out the release package's.
package_skwir-minimal-bin() {
  provides=("skwir-minimal=$pkgver")
  conflicts=('skwir-minimal')
  pkgdesc='A transitional package: skwir-minimal is skwir-base now; before removing it, keep skwir-base-bin: sudo pacman -D --asexplicit skwir-base-bin'
  depends=("skwir-base-bin>=$pkgver")
  install=skwir-minimal-bin.install
  _unpack skwir-minimal
}
