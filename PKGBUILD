# skwir's Arch packages built from main, for the AUR (ADR-040, ADR-041
# amended): those ../PKGBUILD makes from a release, from the repository's
# last commit, each named with -git and standing for the release's.
# Their build and package functions are that PKGBUILD's, word for word
# but for the folder and what they provide (release-tools-check compares
# them); the PDFium they carry is the one the commit pins, which prepare()
# checks. makepkg names the version after the commit (pkgver());
# `just aur-prepare <tag>` publishes it again at each release.
# Maintainer: venator <venator at tutamail dot com>

pkgbase=skwir-git
pkgname=(
  skwir-base-git skwir-documents-git skwir-media-git
  skwir-maps-models-git skwir-remote-git skwir-tools-git
  skwir-print-git skwir-heif-git skwir-tree-sitter-git
  skwir-wasm-git skwir-poppler-git skwir-mupdf-git skwir-git
  skwir-full-git skwir-mermaid-git skwir-math-git skwir-minimal-git
)
pkgver=0.11.0.r0.g82bc1a3
pkgrel=1
pkgdesc='An augmented file manager, for humans and agents (its last commit)'
arch=('x86_64' 'aarch64')
url='https://skwir.org'
_repo='https://github.com/skwir-org/skwir'
license=('Apache-2.0')
# The libraries every helper links, to build them all, and what the
# packages depend on (a split PKGBUILD names it here too).
makedepends=(
  'git'
  'cargo' 'clang' 'cmake' 'python'
  'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'sqlite' 'libarchive'
  'cairo' 'glib2' 'poppler-glib' 'djvulibre' 'libheif' 'gstreamer' 'gst-plugins-base-libs'
  'fontconfig' 'vulkan-icd-loader' 'vulkan-driver'
)
# makepkg's LTO compiles the C that crates build (MuPDF) into GCC's
# intermediate code, which Rust's linker (lld) cannot read.
options=('!lto')
_pdfium=8125
source=("skwir::git+$_repo.git")
source_x86_64=("pdfium-linux-x64-$_pdfium.tgz::https://github.com/bblanchon/pdfium-binaries/releases/download/chromium%2F$_pdfium/pdfium-linux-x64.tgz")
source_aarch64=("pdfium-linux-arm64-$_pdfium.tgz::https://github.com/bblanchon/pdfium-binaries/releases/download/chromium%2F$_pdfium/pdfium-linux-arm64.tgz")
# PDFium's: as tools/package/pdfium.lock pins them.
sha256sums=('SKIP')
sha256sums_x86_64=('e1c3ce6e270cb5e0c20816b379ad9f2c1309972697c505f508de92bf5e7d6659')
sha256sums_aarch64=('8b8818f2ec57d1b213d952ca6d7f0ffeca9d0110487d0e20ad83ba918bc92efa')

pkgver() {
  cd skwir
  # The last release, the commits since and the commit: 0.1.0.r51.g17cf86d.
  git describe --long --tags --match 'v*' | sed 's/^v//; s/\([^-]*-g\)/r\1/; s/-/./g'
}

prepare() {
  cd skwir
  if [ "$(sed -n 's/^release //p' tools/package/pdfium.lock)" != "chromium/$_pdfium" ]; then
    echo "skwir's main pins another PDFium than this PKGBUILD's ($_pdfium):" \
      "the AUR package waits for its update" >&2
    return 1
  fi
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd skwir
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  . tools/build/order-link-env.sh
  # Its helpers are named by the packages that hold them where one is
  # missing, with this base's suffix (skwir_platform::packaged, ADR-041
  # amended): skwir-documents-git, not the release's.
  export SKWIR_PACKAGES=linux-git
  # shellcheck disable=SC2046 # one `-p name` per program
  cargo build --frozen --profile dist $(sed 's/^/-p /' tools/package/programs)
  # The desktop entry and the metainfo in every language translated
  # (ADR-139), by base-devel's gettext.
  tools/package/linux/l10n.sh merge target/l10n
}

# A package's licence and the notices of what its programs link, the
# source's (ADR-063), in the folder named as the package is, whichever
# base made it: skwir looks in skwir-base's for its own
# (crates/platform/src/about.rs).
_licences() {
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$1/"
  if [ -f "tools/package/notices/$1/THIRD-PARTY-NOTICES" ]; then
    install -Dm644 "tools/package/notices/$1/THIRD-PARTY-NOTICES" -t "$pkgdir/usr/share/licenses/$1/"
  fi
}

package_skwir-base-git() {
  provides=("skwir-base=$pkgver")
  # Named skwir-minimal up to 0.9.1, compared with pkgver(), which is `git
  # describe`: built from a tree whose last tag is before v0.9.2
  # (0.9.1.rN), its own skwir-minimal-git is below 0.9.2 too, and the base
  # conflicts with itself. aur-prepare publishes it from the release's
  # tag, after which every build is newer.
  conflicts=('skwir-base' 'skwir-minimal<0.9.2' 'skwir-minimal-git<0.9.2')
  pkgdesc='An augmented file manager, for humans and agents: the program alone'
  # What its programs link, and what skwir opens at run time (the Vulkan
  # loader and a driver for it, fontconfig).
  depends=(
    'libgcc' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'sqlite'
    'fontconfig' 'vulkan-icd-loader' 'vulkan-driver' 'libarchive'
  )
  optdepends=(
    'skwir-git: every feature that shows with nothing added'
    'bubblewrap: LibreOffice, ImageMagick and thumbnailers run isolated'
    'imagemagick: pictures no thumbnailer draws'
    'ffmpeg: still frames of films'
    'plocate: instant name searches over whole disks'
    'udisks2: unmounting volumes from the sidebar'
    "inter-font: skwir's own interface font, when chosen"
    "ttf-jetbrains-mono: skwir's own code font, when chosen"
  )
  # Named skwir-minimal-git up to 0.9.1 (tools/package/packages'
  # `merged`, issue #35): that package of before conflicts with it, the
  # one made below holds nothing. Replaced below that version alone: a
  # repository built from this base (aurutils') holds the empty one too,
  # which an unversioned `replaces` would offer to replace at every -Syu.
  replaces=('skwir-minimal-git<0.9.2')
  cd skwir
  install -Dm755 target/dist/skwir "$pkgdir/usr/bin/skwir"
  # Started under this name, skwir is `skwir view` (ADR-151).
  ln -s skwir "$pkgdir/usr/bin/skw"
  install -Dm755 target/dist/skwir-archive-worker -t "$pkgdir/usr/lib/skwir/"
  install -Dm644 target/l10n/applications/org.skwir.skwir.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 target/l10n/applications/org.skwir.skwir.view.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 target/l10n/metainfo/org.skwir.skwir.metainfo.xml -t "$pkgdir/usr/share/metainfo/"
  # Other programs' Open and Save dialogs, once chosen in Settings
  # (ADR-141): the portal's back end, which the bus starts.
  install -Dm644 tools/package/linux/skwir.portal -t "$pkgdir/usr/share/xdg-desktop-portal/portals/"
  install -Dm644 tools/package/linux/org.freedesktop.impl.portal.desktop.skwir.service -t "$pkgdir/usr/share/dbus-1/services/"
  install -Dm644 crates/ui/assets/org.skwir.skwir.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/skwir-base/"
  _licences skwir-base
}

package_skwir-documents-git() {
  provides=("skwir-documents=$pkgver")
  # The packages merged into it before 0.7.3, compared with pkgver(),
  # which is `git describe`: built from a tree whose last tag is before
  # v0.8.0 (0.7.2.rN), its own skwir-mermaid-git and skwir-math-git are
  # below 0.7.3 too, and the base conflicts with itself. aur-prepare
  # publishes it from the release's tag, after which every build is newer.
  conflicts=(
    'skwir-documents' 'skwir-mermaid<0.7.3' 'skwir-math<0.7.3'
    'skwir-mermaid-git<0.7.3' 'skwir-math-git<0.7.3'
  )
  pkgdesc="skwir's documents and reading: PDFs through PDFium, DjVu, Mermaid diagrams and formulas"
  depends=("skwir-base-git=$pkgver" "skwir-print-git=$pkgver" 'libgcc' 'glibc' 'djvulibre')
  optdepends=(
    'libreoffice-fresh: office documents shown as pages'
    'pandoc-cli: text documents read by Pandoc'
  )
  # Its helpers were skwir's own, and Mermaid's and the formulas' packages
  # of their own, up to 0.7.2 (tools/package/packages' `merged`): their
  # packages of before conflict with it, those made below hold nothing,
  # and are replaced below that version alone, as skwir-base-git's are.
  replaces=('skwir-mermaid-git<0.7.3' 'skwir-math-git<0.7.3')
  # skwir's own, PDFium's, the DjVuLibre reader's (a program linking
  # DjVuLibre, GPL v2 or later, with code under Apache-2.0 is under the
  # GPL v3, ADR-061) and KaTeX's fonts', which the formulas' helper
  # carries.
  license=('Apache-2.0' 'BSD-3-Clause' 'GPL-3.0-only' 'OFL-1.1')
  cd skwir
  for program in skwir-pdf-worker skwir-djvu-worker skwir-djvulibre-worker skwir-mermaid-worker skwir-math-worker; do
    install -Dm755 "target/dist/$program" -t "$pkgdir/usr/lib/skwir/"
  done
  install -Dm755 "$srcdir/lib/libpdfium.so" -t "$pkgdir/usr/lib/skwir/"
  install -Dm644 "$srcdir/LICENSE" "$srcdir"/licenses/* -t "$pkgdir/usr/share/licenses/skwir-documents/pdfium/"
  _licences skwir-documents
}

package_skwir-media-git() {
  provides=("skwir-media=$pkgver")
  conflicts=('skwir-media')
  pkgdesc="skwir's audio and video player, through GStreamer"
  # Its probe asks for GStreamer's playback (base); good and libav play
  # most files. The bad and ugly sets, for the rest, are skwir-full's:
  # the player says when a file needs them (ADR-041 amended).
  depends=(
    "skwir-base-git=$pkgver" 'libgcc' 'glibc' 'gstreamer'
    'gst-plugins-base-libs' 'gst-plugins-base' 'gst-plugins-good'
    'gst-libav'
  )
  optdepends=(
    'gst-plugins-bad: more audio and video formats'
    'gst-plugins-ugly: more audio and video formats'
  )
  cd skwir
  install -Dm755 target/dist/skwir-media-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-media
}

package_skwir-maps-models-git() {
  provides=("skwir-maps-models=$pkgver")
  conflicts=('skwir-maps-models')
  pkgdesc="skwir's 3D models, drawings and G-code drawn in its previews"
  depends=("skwir-base-git=$pkgver" 'libgcc' 'glibc')
  optdepends=('perl-image-exiftool: writing and removing pictures locations')
  # The STEP reader the model helper is built with (ogeom) is under the
  # LGPL 2.1.
  license=('Apache-2.0' 'LGPL-2.1-only')
  cd skwir
  install -Dm755 target/dist/skwir-model-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-maps-models
}

package_skwir-remote-git() {
  provides=("skwir-remote=$pkgver")
  conflicts=('skwir-remote')
  pkgdesc="skwir's remote folders, through sshfs and GVfs, and the phones KDE holds"
  # What remote folders mount through (ADR-077): sshfs for sftp://, GVfs
  # for SMB and the other addresses, and the FUSE the phone helper needs.
  depends=("skwir-base-git=$pkgver" 'libgcc' 'glibc' 'fuse3' 'sshfs' 'gvfs' 'gvfs-smb')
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
  cd skwir
  install -Dm755 target/dist/skwir-kmtp-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-remote
}

package_skwir-tools-git() {
  provides=("skwir-tools=$pkgver")
  conflicts=('skwir-tools')
  pkgdesc="skwir's tools: Git's state and histories beside the files"
  depends=("skwir-base-git=$pkgver" "skwir-print-git=$pkgver" 'libgcc' 'glibc')
  cd skwir
  install -Dm755 target/dist/skwir-git-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-tools
}

package_skwir-print-git() {
  provides=("skwir-print=$pkgver")
  conflicts=('skwir-print')
  pkgdesc="skwir's printing, booklets and Smaller copies"
  depends=("skwir-base-git=$pkgver" 'libgcc' 'glibc')
  cd skwir
  install -Dm755 target/dist/skwir-print-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-print
}

package_skwir-heif-git() {
  provides=("skwir-heif=$pkgver")
  conflicts=('skwir-heif')
  pkgdesc='HEIC and AVIF pictures read by libheif for skwir'
  depends=("skwir-base-git=$pkgver" 'libgcc' 'glibc' 'libheif')
  cd skwir
  install -Dm755 target/dist/skwir-heif-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-heif
}

package_skwir-tree-sitter-git() {
  provides=("skwir-tree-sitter=$pkgver")
  conflicts=('skwir-tree-sitter')
  pkgdesc='Code colored in skwir by the tree-sitter grammars editors installed'
  depends=("skwir-base-git=$pkgver" 'libgcc' 'glibc')
  cd skwir
  install -Dm755 target/dist/skwir-tree-sitter-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-tree-sitter
}

package_skwir-wasm-git() {
  provides=("skwir-wasm=$pkgver")
  conflicts=('skwir-wasm')
  pkgdesc="skwir's plugins from outside that run as WebAssembly modules"
  depends=("skwir-base-git=$pkgver" 'libgcc' 'glibc')
  cd skwir
  install -Dm755 target/dist/skwir-module-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-wasm
}

package_skwir-poppler-git() {
  provides=("skwir-poppler=$pkgver")
  conflicts=('skwir-poppler')
  pkgdesc="skwir's PDF reader through Poppler"
  depends=("skwir-base-git=$pkgver" 'libgcc' 'glibc' 'poppler-glib' 'cairo' 'glib2')
  # skwir's code, linking Poppler (GPL v2 or v3, ADR-042).
  license=('GPL-3.0-only')
  cd skwir
  install -Dm755 target/dist/skwir-poppler-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-poppler
}

package_skwir-mupdf-git() {
  provides=("skwir-mupdf=$pkgver")
  conflicts=('skwir-mupdf')
  pkgdesc="skwir's MuPDF engine: PDFs, and books laid out into pages"
  depends=("skwir-base-git=$pkgver" 'libgcc' 'glibc')
  # skwir's code, linking MuPDF (ADR-014).
  license=('AGPL-3.0-or-later')
  cd skwir
  install -Dm755 target/dist/skwir-mupdf-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-mupdf
}

package_skwir-git() {
  provides=("skwir=$pkgver")
  conflicts=('skwir')
  # Every feature that shows with nothing added (ADR-041 amended): a
  # package holding only its licence, depending on its tier's packages.
  depends=(
    "skwir-base-git=$pkgver" "skwir-documents-git=$pkgver"
    "skwir-media-git=$pkgver" "skwir-maps-models-git=$pkgver"
    "skwir-remote-git=$pkgver" "skwir-tools-git=$pkgver"
    "skwir-print-git=$pkgver" "skwir-heif-git=$pkgver"
    "skwir-tree-sitter-git=$pkgver"
  )
  optdepends=(
    'skwird: name searches answered from an index kept current'
    'skwir-full-git: the other PDF engines, WebAssembly plugins, more audio and video formats'
  )
  cd skwir
  _licences skwir
}

package_skwir-full-git() {
  provides=("skwir-full=$pkgver")
  conflicts=('skwir-full')
  pkgdesc='An augmented file manager, for humans and agents, with everything it can use'
  depends=(
    "skwir-git=$pkgver" "skwir-wasm-git=$pkgver" "skwir-poppler-git=$pkgver"
    "skwir-mupdf-git=$pkgver" 'gst-plugins-bad' 'gst-plugins-ugly'
  )
  optdepends=('skwird: name searches answered from an index kept current')
  cd skwir
  _licences skwir-full
}

# The packages merged into another or renamed (tools/package/packages'
# `merged`), holding only their licence and depending on the one holding
# their files now: an AUR helper that updates what is installed, with
# `pacman -U`, which leaves `replaces` to repositories, updates them to
# these and installs that one in the same transaction, which takes their
# files. Once skwir is updated they can be removed. Each asks that one from
# below alone (ADR-041, amended 2026-12-07): holding nothing, it mixes no
# builds, and once the base no longer makes it, the one a system kept lets
# every later one in, where `=$pkgver` would stop each update after.
package_skwir-mermaid-git() {
  provides=("skwir-mermaid=$pkgver")
  conflicts=('skwir-mermaid')
  pkgdesc='A transitional package: skwir-documents holds Mermaid diagrams now; it can be removed'
  depends=("skwir-documents-git>=$pkgver")
  cd skwir
  _licences skwir-mermaid
}

package_skwir-math-git() {
  provides=("skwir-math=$pkgver")
  conflicts=('skwir-math')
  pkgdesc='A transitional package: skwir-documents holds the formulas now; it can be removed'
  depends=("skwir-documents-git>=$pkgver")
  cd skwir
  _licences skwir-math
}

# skwir-base-git's name up to 0.9.1, made again as those above are. An
# AUR helper may install skwir-base-git as a dependency of it: marked as
# installed explicitly (`pacman -D --asexplicit skwir-base-git`), it
# stays when this is removed with what it needed (`pacman -Rs`), and a
# sweep of orphans leaves it. Its pkgdesc says so, and so does pacman as
# it is installed or updated from the package that held the program
# (skwir-minimal-git.install, beside this PKGBUILD, which aur.py publishes
# with it).
package_skwir-minimal-git() {
  provides=("skwir-minimal=$pkgver")
  conflicts=('skwir-minimal')
  pkgdesc='A transitional package: skwir-minimal is skwir-base now; before removing it, keep skwir-base-git: sudo pacman -D --asexplicit skwir-base-git'
  depends=("skwir-base-git>=$pkgver")
  install=skwir-minimal-git.install
  cd skwir
  _licences skwir-minimal
}
