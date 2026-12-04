# skwir's Arch packages as a release built and checked them, for the AUR
# (ADR-040, ADR-041 amended 2026-11-28): the packages ../PKGBUILD makes,
# which `just release-build` builds on Arch and uploads with the release,
# unpacked as they are, nothing compiled. Each is named with -bin and
# stands for the release's, with its dependencies, which release-tools-check
# compares. They hold while the libraries Arch had at the release keep
# their sonames (libpoppler-glib.so.8, libarchive.so.13, libheif.so.1,
# GStreamer 1.0, libdjvulibre.so.21), as any of the AUR's: one that moves
# asks for a release. makepkg downloads every package of the base. The
# packages merged into skwir-documents, which ../PKGBUILD makes again,
# empty, to be updated, have no -bin twin: skwir-bin was one package
# until the split, and its update takes their files along.
# `just aur-prepare <tag>` fills their checksums, the release's own;
# `just aur-publish <tag>` pushes it (docs/RELEASING.md).
# Maintainer: venator <venator at tutamail dot com>

pkgbase=skwir-bin
pkgname=(
  skwir-minimal-bin skwir-documents-bin skwir-media-bin
  skwir-maps-models-bin skwir-remote-bin skwir-tools-bin
  skwir-print-bin skwir-heif-bin skwir-tree-sitter-bin
  skwir-wasm-bin skwir-poppler-bin skwir-mupdf-bin skwir-bin
  skwir-full-bin
)
pkgver=0.9.0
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
sha256sums=('0c835aa756deb1ce5663f707a9d3328302f3689258dc203955e985849f6c811d' 'e354cca25a7568e8e5d53b6d52f0e3604a45da7e84724264f106d1db38f82506' 'ad967882244f2ecf0dafe91a7ef3163f75cbfee140ec65ffe00d132e05446c07' '2595a4849a7af0385eae03bdf01ef00570fe5afcb9d4034c64c3dc7b26772aeb' '5d22b3ca293b92c69326ac6ae4fad73029625602b4607b4f0fdbf8e9e8c26616' 'eef2916234f5e9286482546863b0710749753e6dcb09ba43d50fa66ee7c24e89' '04067e1e68471b592a62a28832a067fa283d35430dc65b0ba7832638777ce3ce' 'a9f15bb70f1b3ee38bf58b7faddd8b940d9f30bcf04f5b5ffb51d3b122be8300' 'e1728df1e2e33db1ca3053b55a649a7a6de83ec14aa33f4d1d77cf0c658381ac' '8c602c06ae67c8ac43eebd5d5ff4fb3ee0a22a51eb08e603af93b97f089f2afa' 'b16d0c168b386aa8fe259c22bbbe6e0ad0ffdee4dc96cda84cbe36fc2c3af4c2' 'fb312ca837b0233c303d21984d93dbc637b79d466f1521395dee7ff242e2953f' '0e1199197ecfd9c5bd8aede588aa49f23b284d6500ca6babf7f848e221c32df9' '45c3eb3a06da36f65995369e49e06c3e56b5ea8bc66db02b641a12f6a66fd140')

# The files of the release's package `$1`, without pacman's own records.
_unpack() {
  bsdtar -xf "$srcdir/$1-$pkgver-$_rel-x86_64.pkg.tar.zst" -C "$pkgdir" \
    --exclude .PKGINFO --exclude .BUILDINFO --exclude .MTREE --exclude .INSTALL
}

package_skwir-minimal-bin() {
  provides=("skwir-minimal=$pkgver")
  conflicts=('skwir-minimal')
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
  _unpack skwir-minimal
}

package_skwir-documents-bin() {
  provides=("skwir-documents=$pkgver")
  conflicts=('skwir-documents' 'skwir-mermaid<0.7.3' 'skwir-math<0.7.3')
  pkgdesc="skwir's documents and reading: PDFs through PDFium, DjVu, Mermaid diagrams and formulas"
  depends=("skwir-minimal-bin=$pkgver" "skwir-print-bin=$pkgver" 'libgcc' 'glibc' 'djvulibre')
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
    "skwir-minimal-bin=$pkgver" 'libgcc' 'glibc' 'gstreamer'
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
  depends=("skwir-minimal-bin=$pkgver" 'libgcc' 'glibc')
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
  depends=("skwir-minimal-bin=$pkgver" 'libgcc' 'glibc' 'fuse3' 'sshfs' 'gvfs' 'gvfs-smb')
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
  depends=("skwir-minimal-bin=$pkgver" "skwir-print-bin=$pkgver" 'libgcc' 'glibc')
  _unpack skwir-tools
}

package_skwir-print-bin() {
  provides=("skwir-print=$pkgver")
  conflicts=('skwir-print')
  pkgdesc="skwir's printing, booklets and Smaller copies"
  depends=("skwir-minimal-bin=$pkgver" 'libgcc' 'glibc')
  _unpack skwir-print
}

package_skwir-heif-bin() {
  provides=("skwir-heif=$pkgver")
  conflicts=('skwir-heif')
  pkgdesc='HEIC and AVIF pictures read by libheif for skwir'
  depends=("skwir-minimal-bin=$pkgver" 'libgcc' 'glibc' 'libheif')
  _unpack skwir-heif
}

package_skwir-tree-sitter-bin() {
  provides=("skwir-tree-sitter=$pkgver")
  conflicts=('skwir-tree-sitter')
  pkgdesc='Code colored in skwir by the tree-sitter grammars editors installed'
  depends=("skwir-minimal-bin=$pkgver" 'libgcc' 'glibc')
  _unpack skwir-tree-sitter
}

package_skwir-wasm-bin() {
  provides=("skwir-wasm=$pkgver")
  conflicts=('skwir-wasm')
  pkgdesc="skwir's plugins from outside that run as WebAssembly modules"
  depends=("skwir-minimal-bin=$pkgver" 'libgcc' 'glibc')
  _unpack skwir-wasm
}

package_skwir-poppler-bin() {
  provides=("skwir-poppler=$pkgver")
  conflicts=('skwir-poppler')
  pkgdesc="skwir's PDF reader through Poppler"
  depends=("skwir-minimal-bin=$pkgver" 'libgcc' 'glibc' 'poppler-glib' 'cairo' 'glib2')
  # skwir's code, linking Poppler (GPL v2 or v3, ADR-042).
  license=('GPL-3.0-only')
  _unpack skwir-poppler
}

package_skwir-mupdf-bin() {
  provides=("skwir-mupdf=$pkgver")
  conflicts=('skwir-mupdf')
  pkgdesc="skwir's MuPDF engine: PDFs, and books laid out into pages"
  depends=("skwir-minimal-bin=$pkgver" 'libgcc' 'glibc')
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
    "skwir-minimal-bin=$pkgver" "skwir-documents-bin=$pkgver"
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
