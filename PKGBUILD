# Maintainer: executter <executter at hotmail dot com>

pkgname=fontcraft-bin
_pkgname=fontcraft
pkgver=0.2.0
pkgrel=1
pkgdesc='Open-source native font manager: activate, preview and install fonts (binary release)'
arch=('x86_64' 'aarch64')
url='https://github.com/storytold/fontcraft'
# The upstream binary is a Rust program: every crate is linked
# statically. Inventory: the crates whose source paths the binary
# embeds, with their crates.io licenses, completed from Cargo.lock for
# the crates that leave no path (Linux targets, non-dev dependencies),
# the C++ code of HarfBuzz's subsetter, and the fonts, icons and data
# compiled into fontcraft. A crate that offers MIT or Apache-2.0 adds
# nothing; only the other terms are listed. Left out: clipboard-win and
# error-code (BSL-1.0, Windows only), webpki-root-certs
# (CDLA-Permissive-2.0, ureq's platform verifier, not built), zlib-rs
# (locked, but flate2 runs miniz_oxide), slotmap (glow, web builds
# only), option-ext (MPL-2.0, in dirs-sys code that FontCraft does not
# call), craft-update and its ed25519 crates, and xcap (not enabled).
# Nor does the binary hold craft-cms's FOGRA51 and FOGRA52 measurements,
# which have terms of their own.
# Embedded fonts: Inter Regular and SemiBold (craft-libs), sixteen Noto
# Sans faces from craft-fonts (Arabic, Hebrew, Thai, Lao, Georgian, nine
# Indic scripts, Symbols and Symbols 2), egui's Ubuntu Light and Hack,
# and egui-icons (five glyphs of emoji-icon-font). Not embedded, though
# upstream ships their OFL texts in share/doc/fontcraft: the CJK faces of
# craft-fonts (it marks none as an interface face) and its Latin catalog.
# Nor are Noto Emoji and craft-text's SCOWL word list. The four icon
# sets of craft-libs are embedded whole.
license=(
  # FontCraft, the craft-libs crates it builds on (git dependencies),
  # storytold's forks of egui, winit, krilla, kurbo and skrifa; the
  # translations (craft-i18n)
  'MIT OR Apache-2.0'
  # Crates with no choice: MIT only (rfd, zbus, trash, sysinfo, harfrust,
  # yeslogic-fontconfig-sys, the Wayland crates), or Apache-2.0 only
  # (accesskit_winit, codespan-reporting, unicode-general-category);
  # the Phosphor and Tabler icons (MIT); the IBM Carbon icons, and the
  # Google Fonts, Noto and Craft Fonts indexes of craft-font-store
  # (Apache-2.0);
  # Microsoft's USE tables in HarfBuzz (MIT)
  'MIT'
  'Apache-2.0'
  # HarfBuzz's subsetter ("Old MIT"), built from storytold's fork: WOFF2
  # web font kits, previews cut from large faces
  'MIT-Modern-Variant'
  # tiny-skia; brotli and its allocators (WOFF2); encoding_rs (WHATWG
  # data); subtle (rustls)
  'BSD-3-Clause'
  # arrayref (tiny-skia)
  'BSD-2-Clause'
  # ring, rustls-webpki, untrusted (HTTPS); inotify, libloading; the
  # Lucide icons
  'ISC'
  # foldhash (hashbrown, read-fonts)
  'Zlib'
  # xxhash-rust
  'BSL-1.0'
  # ICU crates and the CLDR data of craft-i18n; unicode-normalization,
  # unicode-ident (naga's WGSL parser); HarfBuzz's tables from the
  # Unicode Character Database
  'Unicode-3.0'
  # The Unicode character names of unicode_names2 (Glyphs tab)
  'Unicode-DFS-2016'
  # notify (watched folders); the ICC profiles of krilla (PDF specimens)
  # and of craft-cms (colour picker)
  'CC0-1.0'
  # Mozilla's root certificates, through webpki-roots (ureq)
  'CDLA-Permissive-2.0'
  # Inter, Noto Sans
  'OFL-1.1'
  # Ubuntu Light (egui)
  'Ubuntu-font-1.0'
  # Hack (egui): MIT, with the glyphs of Bitstream Vera Sans Mono
  'Bitstream-Vera'
)
# The binary links only glibc and libgcc_s (ELF NEEDED). Windowing, GPU,
# D-Bus and fontconfig libraries are dlopen'd, which namcap cannot see:
# this list follows the library names found in the binary (same on
# x86_64 and aarch64). No libXrandr among them, unlike upstream's
# nfpm.yaml. HTTPS (the online fonts) trusts the bundled Mozilla
# roots, not the system store.
depends=(
  'dbus'  # file dialogs (portal), Show in Folder (dbus-send)
  'fontconfig'  # the installed fonts; activation relies on it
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
  'vulkan-icd-loader'
  'wayland'
)
# Activation links font files into ~/.local/share/fonts/fontcraft,
# which fontconfig rescans by itself. The interface draws the scripts
# its own faces lack (Chinese and Japanese among its languages) with
# the installed fonts, found through fontconfig: any font that covers
# them serves. Printing runs CUPS's lp, lpstat and lpoptions; Save as
# PDF needs none of them. Show in Folder asks the file manager over
# D-Bus, then falls back to xdg-open, which also opens links. The file
# dialogs use the desktop portal, else zenity.
optdepends=(
  'cups: print specimens and glyph sheets'
  'vulkan-driver: Vulkan rendering (falls back to OpenGL/EGL without one)'
  'xdg-desktop-portal: native open and save dialogs'
  'xdg-utils: open links, and folders when no file manager answers'
  'zenity: open and save dialogs without a desktop portal'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# Keep the upstream binary as released (already stripped, no debug info)
options=('!strip' '!debug')
# As pinned by Cargo.lock at v$pkgver, only used for license texts that
# the tarball lacks: craft-libs (the icon sets), storytold's HarfBuzz
# fork, egui's fonts (byte for byte those of epaint_default_fonts
# 0.37.0 on crates.io), and the CDLA of the root certificates
_craft_libs=f21fef9a1a3df17c14f97e7b4e21c2407636824b
_harfbuzz=cc507829e86aaddaefaf7087a6399dfe76204e77
_epaint_fonts=0.37.0
_webpki_roots=1.0.11
_raw='https://raw.githubusercontent.com/storytold'
_icons="$_raw/craft-libs/$_craft_libs/crates/ui-contract/icons"
_crates='https://static.crates.io/crates'
source=(
  "$_pkgname-$pkgver-LICENSE-lucide.txt::$_icons/lucide/LICENSE"
  "$_pkgname-$pkgver-LICENSE-phosphor.txt::$_icons/phosphor/LICENSE"
  "$_pkgname-$pkgver-LICENSE-carbon.txt::$_icons/carbon/LICENSE"
  "$_pkgname-$pkgver-LICENSE-tabler.txt::$_icons/tabler/LICENSE"
  "$_pkgname-$pkgver-COPYING-HarfBuzz.txt::$_raw/harfbuzz/$_harfbuzz/COPYING"
  "$_pkgname-$pkgver-COPYING-HarfBuzz-ms-use.txt::$_raw/harfbuzz/$_harfbuzz/src/ms-use/COPYING"
  "epaint_default_fonts-$_epaint_fonts.tar.gz::$_crates/epaint_default_fonts/epaint_default_fonts-$_epaint_fonts.crate"
  "webpki-roots-$_webpki_roots.tar.gz::$_crates/webpki-roots/webpki-roots-$_webpki_roots.crate"
)
# The sums match upstream's SHA256SUMS.txt, which is not signed
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums=('b495047bd93a9b06913511076f504daba17d5bbeb3e0650f3bb53a4220329c57'
            'b5b1f1da112d18ea2147decfd48ddc1bf2b5aeb6c265381579340e95b15a2bb2'
            '037b3e9eaff51477b270e9082f54b99175e4dd893548654f00995045b68294b8'
            'b740a1d46122672da62833e97f7e7c8a13fa85cbc7445b584b297cc00dde93db'
            'ba8f810f2455c2f08e2d56bb49b72f37fcf68f1f4fade38977cfd7372050ad64'
            'c2cfccb812fe482101a8f04597dfc5a9991a6b2748266c47ac91b6a5aae15383'
            'cfc1cc505827f4c23eedc297975a0fd038268d41293f389dd8ff3b574aefab19'
            'f5f280bbb2b287bc8e7de7e3852945a0ff50d1bbcb5ed42b6c7a568c546df171')
sha256sums_x86_64=('820c902b9871452b1be17a6a06d1e2d3583a92e8f73bd497683cd37bc7cac2f4')
sha256sums_aarch64=('50adf5c00989d4f4b0b8be805c2085125568f8434a19db5110e36dd391ab78ee')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"

  # The tarball is already an FHS tree (bin/, share/); cp -r keeps its
  # modes (755 binary, 644 data), without the build user as owner
  install -d "$pkgdir/usr"
  cp -r bin share "$pkgdir/usr/"

  # Licenses that are not plain common texts: copyright notices, and the
  # texts of the fonts, icons and code compiled into fontcraft. Of the
  # OFL texts in share/doc/fontcraft, those of the embedded fonts only.
  # The Apache-2.0 text comes with the licenses package.
  local _lic="$pkgdir/usr/share/licenses/$pkgname"
  local _doc="share/doc/$_pkgname"
  install -Dm644 -t "$_lic" "$_doc/"{LICENSE-MIT,NOTICE,OFL-inter.txt} \
    "$_doc/"OFL-noto-sans-{arabic,bengali,devanagari,georgian,gujarati}.txt \
    "$_doc/"OFL-noto-sans-{gurmukhi,hebrew,kannada,lao,malayalam}.txt \
    "$_doc/"OFL-noto-sans-{oriya,symbols,symbols-2,tamil,telugu,thai}.txt

  cd "$srcdir"
  local _f
  for _f in LICENSE-{lucide,phosphor,carbon,tabler}.txt \
    COPYING-HarfBuzz{,-ms-use}.txt; do
    install -Dm644 "$_pkgname-$pkgver-$_f" "$_lic/$_f"
  done
  # egui's fonts: Ubuntu Light, Hack, and egui-icons, a subset of
  # emoji-icon-font
  local _fonts="epaint_default_fonts-$_epaint_fonts/fonts"
  install -Dm644 "$_fonts/UFL.txt" "$_lic/egui-Ubuntu-UFL.txt"
  install -Dm644 "$_fonts/Hack-Regular.txt" "$_lic/egui-Hack.txt"
  install -Dm644 "$_fonts/emoji-icon-font-mit-license.txt" \
    "$_lic/egui-emoji-icon-font-MIT.txt"
  install -Dm644 "webpki-roots-$_webpki_roots/LICENSE" \
    "$_lic/CDLA-Permissive-2.0-webpki-roots.txt"
}
