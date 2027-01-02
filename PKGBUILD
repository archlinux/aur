# Maintainer: executter <executter at hotmail dot com>

pkgname=bicraft-bin
_pkgname=bicraft
pkgver=0.16.3
pkgrel=1
pkgdesc='Open-source native business intelligence app, Power BI alternative (binary release)'
arch=('x86_64')
url='https://github.com/digorpeptra/BIcraft'
# The upstream binaries are Rust programs: every crate is linked
# statically. Inventory: the crates whose source paths the binaries
# embed, checked against upstream's THIRD_PARTY_CRATES.md (from cargo
# metadata, for x86_64 Linux) and completed from Cargo.lock for the
# crates that leave no path, the fonts, icons and data compiled into
# both binaries (THIRD_PARTY_NOTICES.md, ATTRIBUTION.md), and egui's
# fonts in bicraft. A crate that offers MIT or Apache-2.0 (with or
# without the LLVM exception) adds nothing; only the other terms are
# listed. Left out: clipboard-win and error-code (BSL-1.0, Windows
# only), zlib-rs (locked, but flate2 runs miniz_oxide), and the build
# time crates (ar_archive_writer, the derive macros). The Natural Earth
# map data is in the public domain.
license=(
  # BIcraft, and the DeckCraft and DashCraft code it ports
  'MIT OR Apache-2.0'
  # Crates with no choice: MIT only (rfd, zbus, harfrust, ruzstd,
  # glutin-winit, the Wayland crates), or Apache-2.0 only (swc, the
  # TypeScript compiler of custom visuals; winit, glutin,
  # accesskit_winit, rpassword); Microsoft's XPress9 codec (ported),
  # PBIR and report theme schemas and best practice rules; Lucide's
  # icons drawn from Feather; mimalloc, Microsoft's C memory allocator;
  # parts of AWS-LC, the C cryptography library of aws-lc-rs
  # (fiat-crypto: MIT, OpenSSL: Apache-2.0)
  'MIT'
  'Apache-2.0'
  # tiny-skia, subtle, encoding_rs (the WHATWG tables), alloc-no-stdlib
  # and alloc-stdlib (Brotli); d3's chart layout algorithms (ported);
  # Jitter Entropy (AWS-LC)
  'BSD-3-Clause'
  # arrayref (tiny-skia)
  'BSD-2-Clause'
  # aws-lc-rs and AWS-LC, rustls-webpki, untrusted, libloading; the
  # Lucide icons
  'ISC'
  # foldhash (hashbrown, read-fonts)
  'Zlib'
  # ICU crates (idna, BIcraft's file name checks), unicode-properties
  # (epaint); Unicode CLDR 48 locale data
  'Unicode-3.0'
  # Mozilla's root certificates, through webpki-roots
  'CDLA-Permissive-2.0'
  # GeoNames towns and postal codes, for the maps (credited in NOTICE)
  'CC-BY-4.0'
  # Selawik, Carlito (renamed BIcraft Metric Sans), Arimo, Tinos,
  # Cousine, Caladea, Gelasio, Noto Sans, Symbols, Math and Emoji
  # subsets; Noto Sans Thai, Noto Color Emoji; egui's Noto Emoji
  'OFL-1.1'
  # Ubuntu Light (egui)
  'Ubuntu-font-1.0'
  # Hack (egui): MIT, with the glyphs of Bitstream Vera Sans Mono
  'Bitstream-Vera'
)
# The binaries link only glibc and libgcc_s (ELF NEEDED). bicraft
# dlopens its windowing, GPU and D-Bus libraries, which namcap cannot
# see: this list follows the library names found in it. bicraft-cli
# loads none.
depends=(
  'dbus'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'  # libEGL, libGL: the OpenGL renderers (wgpu's, --renderer gl)
  'libx11'
  'libxcb'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'  # the window cannot open on X11 without it
  'libxrender'  # --renderer gl panics on X11 without it (glutin)
  'vulkan-icd-loader'
  'wayland'
)
# The bundled fonts lack CJK, Arabic, Hebrew and Devanagari: such text
# draws as boxes without a system font. The window, its Japanese
# and Chinese interface included, looks for known families, then for any
# font with the glyph (crates/render/src/fallback.rs). Page renders and
# PDF exports (report.render, report.export_pdf) look up family names
# only (FALLBACK_FAMILIES in crates/render/src/fonts.rs). Neither uses
# fontconfig.
# Links open through webbrowser: xdg-settings first, then gio open or
# kde-open by desktop. bicraft-cli view and Open in Power BI Desktop
# run xdg-open alone. The file dialogs use the desktop portal, else
# zenity. A start from a menu that fails is told by zenity, kdialog or
# xmessage, else by a notification (apps/bicraft-desktop/src/unopened.rs).
# Python.Execute needs pandas and numpy, R.Execute base R only.
# TLS trusts the bundled Mozilla roots, and adds the system store when
# there is one (rustls-native-certs, crates/env/src/authority.rs).
optdepends=(
  'ca-certificates: trust the certificate authorities added to the system'
  'git: compare and merge revisions of a report (bicraft-cli diff --git, merge --git, merge-driver)'
  'noto-fonts: Arabic, Hebrew and Devanagari text'
  'noto-fonts-cjk: Chinese, Japanese and Korean text'
  'python-pandas: Python scripts in Power Query (Python.Execute)'
  'r: R scripts in Power Query (R.Execute)'
  'vulkan-driver: Vulkan rendering (falls back to OpenGL without one)'
  'xdg-desktop-portal: native open and save dialogs'
  'xdg-utils: open links, the live viewer and Open in Power BI Desktop'
  'zenity: open and save dialogs without a desktop portal'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# Keep the upstream binaries as released (already stripped, no debug info)
options=('!strip' '!debug')
# The sums match upstream's SHA256SUMS, which is not signed
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x64.tar.gz")
sha256sums_x86_64=('9f5ad5cccb0125e8b3cdbea625665a04e698e35dd364cdce01185b83a5073330')

package() {
  cd "$_pkgname-$pkgver-linux-x64"

  # The tarball is already an FHS tree (bin/, share/); cp -r keeps its
  # modes (755 binaries, 644 data). install.sh, upstream's installer
  # for ~/.local, is left out.
  install -d "$pkgdir/usr"
  cp -r bin share "$pkgdir/usr/"

  # Licenses that are not plain common texts: copyright notices, the
  # texts of the material compiled into the binaries (licenses/), and
  # those of every crate (THIRD_PARTY_CRATES.md, egui's fonts and the
  # CDLA included). The Apache-2.0 and CC-BY-4.0 texts come with the
  # licenses package.
  local _lic="$pkgdir/usr/share/licenses/$pkgname"
  local _doc="share/doc/$_pkgname"
  install -d "$_lic"
  cp -r "$_doc/"{LICENSE-MIT,NOTICE,THIRD_PARTY_CRATES.md,licenses} "$_lic/"
}
