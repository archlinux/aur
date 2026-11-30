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
pkgver=0.8.0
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
sha256sums=('879cb5dc69481f5d729b5a6123dabe54e6827d78ff14a1e2af018ff1bbb84e51' '031e235b5d8b99e960ad38451e9ffa96d0de7f3be3f9a4fe61fbabd7381ddb86' '285049c2f30ab84b7b730b42172d71406f608dc4b2b27b63a139c40a856fd18b' 'a9086fba2da977599bc9f40743538d0d030f9043bf69afa0910a2792b898ac74' 'a0365084f5409f799cfa39df7965ef48972a6e689f414ff0fba2ae6a940aca6a' '3c015ec10973031c490edc1f85ec89df0e4240421c2c72f1ce9345e89343a062' 'e3297a1da86772a1cd6ea4bb9208ca2b0be15763a548d0a2b8c8921db6d2c661' 'e40f50c6b19cfb524b1d62d648fb6b0e2f296d00559918849d66af3995d8e4a3' 'd7b38d7eb60c81969d9a4b8e2762d67918d2daa4631895e3a0d33f9d92ed2980' 'f2ed7d7b98bd19669876a9ac269e3392f828a65ecac6ac2ef6c763e70956695c' '32efe993931e21ee791c3fcfea03060614c12c5884cc4851c5f305d78f6f70a2' '92c14c0175c5bd586aae10427a7197fd338b98727325f4bc41a5f5bf3aa0bef1' '9cc22fff7966872efd90b7101b579c587b382de3177789c5f90f67c9b518aa75' '55e219acf4d18691f88bdea5ee8ca8cf6e23af6694a8ce49b3c9c4a5f5745cce')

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
  depends=('skwir-minimal-bin' 'skwir-print-bin' 'libgcc' 'glibc' 'djvulibre')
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
    'skwir-minimal-bin' 'libgcc' 'glibc' 'gstreamer' 'gst-plugins-base-libs'
    'gst-plugins-base' 'gst-plugins-good' 'gst-libav'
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
  depends=('skwir-minimal-bin' 'libgcc' 'glibc')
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
  depends=('skwir-minimal-bin' 'libgcc' 'glibc' 'fuse3' 'sshfs' 'gvfs' 'gvfs-smb')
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
  depends=('skwir-minimal-bin' 'skwir-print-bin' 'libgcc' 'glibc')
  _unpack skwir-tools
}

package_skwir-print-bin() {
  provides=("skwir-print=$pkgver")
  conflicts=('skwir-print')
  pkgdesc="skwir's printing, booklets and Smaller copies"
  depends=('skwir-minimal-bin' 'libgcc' 'glibc')
  _unpack skwir-print
}

package_skwir-heif-bin() {
  provides=("skwir-heif=$pkgver")
  conflicts=('skwir-heif')
  pkgdesc='HEIC and AVIF pictures read by libheif for skwir'
  depends=('skwir-minimal-bin' 'libgcc' 'glibc' 'libheif')
  _unpack skwir-heif
}

package_skwir-tree-sitter-bin() {
  provides=("skwir-tree-sitter=$pkgver")
  conflicts=('skwir-tree-sitter')
  pkgdesc='Code colored in skwir by the tree-sitter grammars editors installed'
  depends=('skwir-minimal-bin' 'libgcc' 'glibc')
  _unpack skwir-tree-sitter
}

package_skwir-wasm-bin() {
  provides=("skwir-wasm=$pkgver")
  conflicts=('skwir-wasm')
  pkgdesc="skwir's plugins from outside that run as WebAssembly modules"
  depends=('skwir-minimal-bin' 'libgcc' 'glibc')
  _unpack skwir-wasm
}

package_skwir-poppler-bin() {
  provides=("skwir-poppler=$pkgver")
  conflicts=('skwir-poppler')
  pkgdesc="skwir's PDF reader through Poppler"
  depends=('skwir-minimal-bin' 'libgcc' 'glibc' 'poppler-glib' 'cairo' 'glib2')
  # skwir's code, linking Poppler (GPL v2 or v3, ADR-042).
  license=('GPL-3.0-only')
  _unpack skwir-poppler
}

package_skwir-mupdf-bin() {
  provides=("skwir-mupdf=$pkgver")
  conflicts=('skwir-mupdf')
  pkgdesc="skwir's MuPDF engine: PDFs, and books laid out into pages"
  depends=('skwir-minimal-bin' 'libgcc' 'glibc')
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
    'skwir-minimal-bin' 'skwir-documents-bin' 'skwir-media-bin' 'skwir-maps-models-bin'
    'skwir-remote-bin' 'skwir-tools-bin' 'skwir-print-bin' 'skwir-heif-bin' 'skwir-tree-sitter-bin'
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
    'skwir-bin' 'skwir-wasm-bin' 'skwir-poppler-bin' 'skwir-mupdf-bin'
    'gst-plugins-bad' 'gst-plugins-ugly'
  )
  optdepends=('skwird: name searches answered from an index kept current')
  _unpack skwir-full
}
