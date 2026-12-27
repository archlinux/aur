# Maintainer: executter <executter at hotmail dot com>

pkgname=paramaxis-bin
_pkgname=paramaxis
pkgver=0.1.2
pkgrel=1
pkgdesc='Open-source parametric BIM authoring app, with IFC, DWG and DXF exchange (binary release)'
arch=('x86_64' 'aarch64')
url='https://github.com/UCSLabs/paramaxis'
# The upstream binaries are Rust programs: every crate is linked
# statically. Inventory: upstream's notices.txt, which names the license
# of each crate in Cargo.lock, checked against the crates whose source
# paths the binaries embed, and the fonts and spelling dictionaries
# compiled in. A crate that offers MIT or Apache-2.0 adds nothing; only
# the other terms are listed. Left out: clipboard-win and error-code
# (BSL-1.0, Windows only).
license=(
  # Paramaxis
  'MIT OR Apache-2.0'
  # Crates with no choice: MIT only, or Apache-2.0 only (winit,
  # ab_glyph, clipboard_wayland, codespan-reporting, gethostname, laz,
  # mundy, spirv, unicode-linebreak)
  'MIT'
  'Apache-2.0'
  # tiny-skia, encoding_rs (WHATWG data), subtle
  'BSD-3-Clause'
  # arrayref (tiny-skia), kamadak-exif and mutate_once (iced)
  'BSD-2-Clause'
  # libloading
  'ISC'
  # foldhash (hashbrown), slotmap
  'Zlib'
  # unicode-ident (naga), unicode-properties, the character tables of
  # Rust's standard library
  'Unicode-3.0'
  # acadrust (DWG and DXF), spellbook (spelling), both unmodified;
  # notices.txt says where their source is
  'MPL-2.0'
  # hexf-parse (naga)
  'CC0-1.0'
  # Fira Sans (text in models and drawings), Cantarell (title bar drawn
  # on Wayland by sctk-adwaita)
  'OFL-1.1'
  # British and American dictionaries: the SCOWL word list, under Kevin
  # Atkinson's notice (close to HPND-sell-variant, outside its matching
  # guidelines), and the affix files from Geoff Kuenning's Ispell
  'LicenseRef-SCOWL'
  'BSD-Mark-Modifications'
)
# The binaries link only glibc and libgcc_s (ELF NEEDED). Windowing,
# GPU and D-Bus libraries are dlopen'd by paramaxis, which namcap cannot
# see: this list follows the library names found in it (same on x86_64
# and aarch64). No libXrandr among them, unlike upstream's nfpm.yaml.
# paramaxis-cli loads none.
depends=(
  'dbus'  # file dialogs, through the desktop portal
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'  # libEGL: OpenGL fallback of wgpu
  'libx11'
  'libxcb'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'  # the window cannot open on X11 without it
  'ttf-font'  # the interface has no font of its own: no text without one
  'vulkan-icd-loader'
  'wayland'
)
# Printing runs CUPS's lp and lpstat, which come with cups, not with
# libcups; saving as PDF needs neither, and Preview hands the PDF to
# xdg-open. Any installed font serves for the scripts that Fira Sans
# lacks: Paramaxis reads the font folders itself, without fontconfig.
optdepends=(
  'cups: print sheets and views on the system printers'
  'vulkan-driver: Vulkan rendering (falls back to OpenGL/EGL without one)'
  'xdg-desktop-portal: native open and save dialogs, light or dark theme of the desktop'
  'xdg-utils: preview prints in the PDF reader with xdg-open'
  'zenity: open and save dialogs without a desktop portal'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# Keep the upstream binaries as released (already stripped, no debug info)
options=('!strip' '!debug')
# The tarball lacks the licenses of what is compiled in: they are only
# in the programs (Help > Licences and notices, paramaxis-cli notices),
# made from this file.
source=("$_pkgname-$pkgver-notices.txt::https://raw.githubusercontent.com/UCSLabs/$_pkgname/v$pkgver/crates/paramaxis-core/notices.txt")
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums=('a73f9df95281754428b56d571b34935be8827036e2f8698a873aadf0d7276e6a')
sha256sums_x86_64=('bd862202b5e5b85062ff0b98579a496ad5385a5f50c00fbceb4b5b6f4e7d68d9')
sha256sums_aarch64=('e3433b3cdadd53821e16cf33e1368094525206088fe7e9b9d8a4fa614ee3d70e')

package() {
  # The tarball is already an FHS tree (bin/, share/); cp -r keeps its
  # modes (755 binaries, 644 data). install.sh, upstream's installer for
  # ~/.local, is left out.
  install -d "$pkgdir/usr"
  cp -r "$_pkgname-$pkgver-linux-$CARCH"/{bin,share} "$pkgdir/usr/"

  # Licenses that are not plain common texts: MIT with its copyright
  # line, and the notices of the crates, fonts and dictionaries. The
  # Apache-2.0 text comes with the licenses package.
  local _lic="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 "$pkgdir/usr/share/doc/$_pkgname/LICENSE-MIT" -t "$_lic"
  install -Dm644 "$_pkgname-$pkgver-notices.txt" "$_lic/notices.txt"
}
