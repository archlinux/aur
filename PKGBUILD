# skwir's Arch packages, for the AUR (ADR-040, ADR-041 amended
# 2026-11-28): built from a release's source with Arch's own Rust, PDFium
# from the release tools/package/pdfium.lock pins (aur/build.sh checks
# they agree). The packages are those tools/package/packages lists, as
# Debian's and Fedora's (crates/skwir/Cargo.toml), with the same files:
# skwir-base the program, each group's helpers a package depending on
# it and on what they link, `skwir` and `skwir-full` the tiers, and the
# packages merged into another or renamed (skwir-minimal, skwir-base's
# name up to 0.9.1) made again, empty, to be updated.
# skwir-git/ builds the same packages from main, skwir-bin/ installs those
# a release built from this PKGBUILD. `just package-aur` writes each
# .SRCINFO beside its PKGBUILD. `just aur-prepare <tag>` fills the source
# checksums in separate checkouts; `just aur-publish <tag>` pushes their
# reviewed PKGBUILD and .SRCINFO to the AUR (docs/RELEASING.md).
# Maintainer: venator <venator at tutamail dot com>

pkgbase=skwir
pkgname=(
  skwir-base skwir-documents skwir-media skwir-maps-models skwir-remote
  skwir-tools skwir-print skwir-heif skwir-tree-sitter skwir-wasm
  skwir-poppler skwir-mupdf skwir skwir-full skwir-mermaid skwir-math
  skwir-minimal
)
pkgver=0.11.0
pkgrel=1
pkgdesc='An augmented file manager, for humans and agents'
arch=('x86_64' 'aarch64')
url='https://skwir.org'
_repo='https://github.com/skwir-org/skwir'
license=('Apache-2.0')
# The libraries every helper links, to build them all, and what the
# packages depend on (a split PKGBUILD names it here too).
makedepends=(
  'cargo' 'clang' 'cmake' 'python'
  'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'sqlite' 'libarchive'
  'cairo' 'glib2' 'poppler-glib' 'djvulibre' 'libheif' 'gstreamer' 'gst-plugins-base-libs'
  'fontconfig' 'vulkan-icd-loader' 'vulkan-driver'
)
# makepkg's LTO compiles the C that crates build (MuPDF) into GCC's
# intermediate code, which Rust's linker (lld) cannot read.
options=('!lto')
_pdfium=8125
source=("$pkgbase-$pkgver.tar.gz::$_repo/archive/v$pkgver.tar.gz")
source_x86_64=("pdfium-linux-x64-$_pdfium.tgz::https://github.com/bblanchon/pdfium-binaries/releases/download/chromium%2F$_pdfium/pdfium-linux-x64.tgz")
source_aarch64=("pdfium-linux-arm64-$_pdfium.tgz::https://github.com/bblanchon/pdfium-binaries/releases/download/chromium%2F$_pdfium/pdfium-linux-arm64.tgz")
# skwir's: filled by aur-prepare after the release tag is pushed; PDFium's: as
# tools/package/pdfium.lock pins them.
sha256sums=('a9afc006e2f062ef4bcf8a03133ba0e56073ae5ef1718b51d96c7d76976dff05')
sha256sums_x86_64=('e1c3ce6e270cb5e0c20816b379ad9f2c1309972697c505f508de92bf5e7d6659')
sha256sums_aarch64=('8b8818f2ec57d1b213d952ca6d7f0ffeca9d0110487d0e20ad83ba918bc92efa')

prepare() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  . tools/build/order-link-env.sh
  # Its helpers are named by the packages that hold them where one is
  # missing (skwir_platform::packaged, ADR-041 amended).
  export SKWIR_PACKAGES=linux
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

package_skwir-base() {
  pkgdesc='An augmented file manager, for humans and agents: the program alone'
  # What its programs link, and what skwir opens at run time (the Vulkan
  # loader and a driver for it, fontconfig).
  depends=(
    'libgcc' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'sqlite'
    'fontconfig' 'vulkan-icd-loader' 'vulkan-driver' 'libarchive'
  )
  optdepends=(
    'skwir: every feature that shows with nothing added'
    'bubblewrap: LibreOffice, ImageMagick and thumbnailers run isolated'
    'imagemagick: pictures no thumbnailer draws'
    'ffmpeg: still frames of films'
    'plocate: instant name searches over whole disks'
    'udisks2: unmounting volumes from the sidebar'
    "inter-font: skwir's own interface font, when chosen"
    "ttf-jetbrains-mono: skwir's own code font, when chosen"
  )
  # Named skwir-minimal up to 0.9.1 (tools/package/packages' `merged`,
  # issue #35): that package of before conflicts with it, the one made
  # below holds nothing. Replaced below that version alone: a repository
  # built from this base (aurutils') holds the empty one too, which an
  # unversioned `replaces` would offer to replace at every -Syu.
  conflicts=('skwir-minimal<0.9.2')
  replaces=('skwir-minimal<0.9.2')
  cd "$pkgbase-$pkgver"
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

package_skwir-documents() {
  pkgdesc="skwir's documents and reading: PDFs through PDFium, DjVu, Mermaid diagrams and formulas"
  depends=("skwir-base=$pkgver" "skwir-print=$pkgver" 'libgcc' 'glibc' 'djvulibre')
  optdepends=(
    'libreoffice-fresh: office documents shown as pages'
    'pandoc-cli: text documents read by Pandoc'
  )
  # Its helpers were skwir's own, and Mermaid's and the formulas' packages
  # of their own, up to 0.7.2 (tools/package/packages' `merged`): their
  # packages of before conflict with it, those made below hold nothing,
  # and are replaced below that version alone, as skwir-base's are.
  conflicts=('skwir-mermaid<0.7.3' 'skwir-math<0.7.3')
  replaces=('skwir-mermaid<0.7.3' 'skwir-math<0.7.3')
  # skwir's own, PDFium's, the DjVuLibre reader's (a program linking
  # DjVuLibre, GPL v2 or later, with code under Apache-2.0 is under the
  # GPL v3, ADR-061) and KaTeX's fonts', which the formulas' helper
  # carries.
  license=('Apache-2.0' 'BSD-3-Clause' 'GPL-3.0-only' 'OFL-1.1')
  cd "$pkgbase-$pkgver"
  for program in skwir-pdf-worker skwir-djvu-worker skwir-djvulibre-worker skwir-mermaid-worker skwir-math-worker; do
    install -Dm755 "target/dist/$program" -t "$pkgdir/usr/lib/skwir/"
  done
  install -Dm755 "$srcdir/lib/libpdfium.so" -t "$pkgdir/usr/lib/skwir/"
  install -Dm644 "$srcdir/LICENSE" "$srcdir"/licenses/* -t "$pkgdir/usr/share/licenses/skwir-documents/pdfium/"
  _licences skwir-documents
}

package_skwir-media() {
  pkgdesc="skwir's audio and video player, through GStreamer"
  # Its probe asks for GStreamer's playback (base); good and libav play
  # most files. The bad and ugly sets, for the rest, are skwir-full's:
  # the player says when a file needs them (ADR-041 amended).
  depends=(
    "skwir-base=$pkgver" 'libgcc' 'glibc' 'gstreamer'
    'gst-plugins-base-libs' 'gst-plugins-base' 'gst-plugins-good'
    'gst-libav'
  )
  optdepends=(
    'gst-plugins-bad: more audio and video formats'
    'gst-plugins-ugly: more audio and video formats'
  )
  cd "$pkgbase-$pkgver"
  install -Dm755 target/dist/skwir-media-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-media
}

package_skwir-maps-models() {
  pkgdesc="skwir's 3D models, drawings and G-code drawn in its previews"
  depends=("skwir-base=$pkgver" 'libgcc' 'glibc')
  optdepends=('perl-image-exiftool: writing and removing pictures locations')
  # The STEP reader the model helper is built with (ogeom) is under the
  # LGPL 2.1.
  license=('Apache-2.0' 'LGPL-2.1-only')
  cd "$pkgbase-$pkgver"
  install -Dm755 target/dist/skwir-model-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-maps-models
}

package_skwir-remote() {
  pkgdesc="skwir's remote folders, through sshfs and GVfs, and the phones KDE holds"
  # What remote folders mount through (ADR-077): sshfs for sftp://, GVfs
  # for SMB and the other addresses, and the FUSE the phone helper needs.
  depends=("skwir-base=$pkgver" 'libgcc' 'glibc' 'fuse3' 'sshfs' 'gvfs' 'gvfs-smb')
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
  cd "$pkgbase-$pkgver"
  install -Dm755 target/dist/skwir-kmtp-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-remote
}

package_skwir-tools() {
  pkgdesc="skwir's tools: Git's state and histories beside the files"
  depends=("skwir-base=$pkgver" "skwir-print=$pkgver" 'libgcc' 'glibc')
  cd "$pkgbase-$pkgver"
  install -Dm755 target/dist/skwir-git-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-tools
}

package_skwir-print() {
  pkgdesc="skwir's printing, booklets and Smaller copies"
  depends=("skwir-base=$pkgver" 'libgcc' 'glibc')
  cd "$pkgbase-$pkgver"
  install -Dm755 target/dist/skwir-print-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-print
}

package_skwir-heif() {
  pkgdesc='HEIC and AVIF pictures read by libheif for skwir'
  depends=("skwir-base=$pkgver" 'libgcc' 'glibc' 'libheif')
  cd "$pkgbase-$pkgver"
  install -Dm755 target/dist/skwir-heif-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-heif
}

package_skwir-tree-sitter() {
  pkgdesc='Code colored in skwir by the tree-sitter grammars editors installed'
  depends=("skwir-base=$pkgver" 'libgcc' 'glibc')
  cd "$pkgbase-$pkgver"
  install -Dm755 target/dist/skwir-tree-sitter-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-tree-sitter
}

package_skwir-wasm() {
  pkgdesc="skwir's plugins from outside that run as WebAssembly modules"
  depends=("skwir-base=$pkgver" 'libgcc' 'glibc')
  cd "$pkgbase-$pkgver"
  install -Dm755 target/dist/skwir-module-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-wasm
}

package_skwir-poppler() {
  pkgdesc="skwir's PDF reader through Poppler"
  depends=("skwir-base=$pkgver" 'libgcc' 'glibc' 'poppler-glib' 'cairo' 'glib2')
  # skwir's code, linking Poppler (GPL v2 or v3, ADR-042).
  license=('GPL-3.0-only')
  cd "$pkgbase-$pkgver"
  install -Dm755 target/dist/skwir-poppler-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-poppler
}

package_skwir-mupdf() {
  pkgdesc="skwir's MuPDF engine: PDFs, and books laid out into pages"
  depends=("skwir-base=$pkgver" 'libgcc' 'glibc')
  # skwir's code, linking MuPDF (ADR-014).
  license=('AGPL-3.0-or-later')
  cd "$pkgbase-$pkgver"
  install -Dm755 target/dist/skwir-mupdf-worker -t "$pkgdir/usr/lib/skwir/"
  _licences skwir-mupdf
}

package_skwir() {
  # Every feature that shows with nothing added (ADR-041 amended): a
  # package holding only its licence, depending on its tier's packages.
  depends=(
    "skwir-base=$pkgver" "skwir-documents=$pkgver" "skwir-media=$pkgver"
    "skwir-maps-models=$pkgver" "skwir-remote=$pkgver" "skwir-tools=$pkgver"
    "skwir-print=$pkgver" "skwir-heif=$pkgver" "skwir-tree-sitter=$pkgver"
  )
  optdepends=(
    'skwird: name searches answered from an index kept current'
    'skwir-full: the other PDF engines, WebAssembly plugins, more audio and video formats'
  )
  cd "$pkgbase-$pkgver"
  _licences skwir
}

package_skwir-full() {
  pkgdesc='An augmented file manager, for humans and agents, with everything it can use'
  depends=(
    "skwir=$pkgver" "skwir-wasm=$pkgver" "skwir-poppler=$pkgver"
    "skwir-mupdf=$pkgver" 'gst-plugins-bad' 'gst-plugins-ugly'
  )
  optdepends=('skwird: name searches answered from an index kept current')
  cd "$pkgbase-$pkgver"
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
package_skwir-mermaid() {
  pkgdesc='A transitional package: skwir-documents holds Mermaid diagrams now; it can be removed'
  depends=("skwir-documents>=$pkgver")
  cd "$pkgbase-$pkgver"
  _licences skwir-mermaid
}

package_skwir-math() {
  pkgdesc='A transitional package: skwir-documents holds the formulas now; it can be removed'
  depends=("skwir-documents>=$pkgver")
  cd "$pkgbase-$pkgver"
  _licences skwir-math
}

# skwir-base's name up to 0.9.1, made again as those above are. An AUR
# helper may install skwir-base as a dependency of it: marked as
# installed explicitly (`pacman -D --asexplicit skwir-base`), skwir-base
# stays when this is removed with what it needed (`pacman -Rs`), and a
# sweep of orphans leaves it. Its pkgdesc says so, and so does pacman as
# it is installed or updated from the package that held the program
# (skwir-minimal.install, beside this PKGBUILD, which aur.py publishes with
# it).
package_skwir-minimal() {
  pkgdesc='A transitional package: skwir-minimal is skwir-base now; before removing it, keep skwir-base: sudo pacman -D --asexplicit skwir-base'
  depends=("skwir-base>=$pkgver")
  install=skwir-minimal.install
  cd "$pkgbase-$pkgver"
  _licences skwir-minimal
}
