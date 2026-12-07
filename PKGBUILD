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
pkgver=0.9.2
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
sha256sums=('71dbb39b7803797c0d79eb73d711cc02c036fad71b2217a2618cb366cc491bc5' 'f14202a2a03a055ad67295a26366cb0529f149b5146c3091dfa527c93221f703' '5a510b5e9b50c0ad6b414a59323ddb334a797712d542c2b24568e830956d7d1a' '198de068ec270102b76afc4ab0a756a1ac207e35431635b274c2fa28d3ce09f6' '9b3800f1230e05ffad1619d793cee5ef07258f65240db8b74a766f9421c448cf' 'a7f79e61e350fcfa7cee60f407321d5a66308f4e17eb8da0613d3c72daf22d56' '4800e5168efdf4d8b3cdccc3c8b13a8844a50d19e727ff83e09061720904c487' 'b62dd1749ba1034953a850e77adf7076b292031739319f4b9cc94387a73b8802' '05d5d1d74280cdbb8c2346dc495de91a4fa2594a882633c6f69f88c8e67a2827' 'b54c15131144099fea86f5ea3c4e558bee117504ac9a4274f6ea3b18d2a662eb' '7de6ad7c09111da8558f0e3c02bbf2b272e43bbb61f928533ee293597d73f1d0' '3149f54b2ad2adecf812b5a1d5febd453e2f79ccb76a52f3c5d7af67731abc88' '73f4186d5c6a24b61f95c9d4f7edb25da70de6f45337b1d66f4872fd6add5171' '53c15e2ffe6eeeb021d1c97cfa1ef6a812e70b21571dd0b675a486f7c0a4d0b9' 'a7701e94ef74cde02a99e25c38cfd7f6df3287b24e0e458bdf09bba7b008d659')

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
