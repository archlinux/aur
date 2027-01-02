# Maintainer: executter <executter at hotmail dot com>

pkgname=notecraft-bin
_pkgname=notecraft
pkgver=0.0.48
pkgrel=1
pkgdesc='Open-source native note-taking app, OneNote alternative (binary release)'
arch=('x86_64' 'aarch64')
url='https://notecraft.cloud'
_repo='https://github.com/AlienTechSoftware/notecraft'
# The upstream binaries are Rust programs: every crate is linked
# statically. Inventory: the crates whose source paths the binaries
# embed, with their crates.io licenses, completed from Cargo.lock for
# the crates that leave no path (Linux targets, non-dev dependencies),
# the craft-libs crates (git dependencies), the fonts, dictionary and
# pictures compiled into notecraft (notecraft-cli has none), and the
# speech recognizer bundled for dictation (share/notecraft/voice). A
# crate that offers MIT or Apache-2.0 adds nothing; only the other
# terms are listed. Left out: clipboard-win and error-code (BSL-1.0,
# Windows only), webpki-root-certs (CDLA-Permissive-2.0, browser build
# only), aws-lc-rs and aws-lc-sys (not linked), colored (MPL-2.0, test
# tooling only), uniffi (MPL-2.0, Android build only), the OCR models
# (CC-BY-SA-4.0, browser build only: the desktop app reads them from a
# folder the user picks). Embedded fonts: Ubuntu Regular, Noto Sans
# (bold page titles), Noto Naskh Arabic, Noto Sans Hebrew, Devanagari,
# Bengali, Gujarati, Gurmukhi, Kannada, Malayalam, Oriya, Tamil,
# Telugu, Georgian and CJK SC, Noto Emoji, Twemoji Mozilla and the
# KaTeX fonts (upstream ships their license texts), egui's Ubuntu
# Light and Hack and five glyphs of emoji-icon-font, and Cantarell
# (title bar drawn on Wayland by sctk-adwaita), whose notices are in
# the font itself.
license=(
  # NoteCraft, and the craft-libs crates it builds on
  'MIT OR Apache-2.0'
  # Crates with no choice: MIT only, or Apache-2.0 only (cpal,
  # ab_glyph_rasterizer, codespan-reporting, flatbuffers,
  # unicode-general-category, ring); hayro (PDF printouts), used under
  # MIT; Microsoft's Fluent UI icons and Fluent emoji (stickers);
  # whisper.cpp and the Whisper base model (MIT)
  'MIT'
  'Apache-2.0'
  # tiny-skia, encoding_rs (WHATWG data), subtle, alloc-no-stdlib and
  # alloc-stdlib (JPEG XL); the PDFium substitute fonts of
  # hayro-interpret
  'BSD-3-Clause'
  # arrayref (tiny-skia)
  'BSD-2-Clause'
  # ring, rustls-webpki, untrusted (HTTPS), libloading
  'ISC'
  # foldhash (hashbrown), slotmap, zlib-rs
  'Zlib'
  # ICU crates (text segmentation, idna), unicode-normalization
  'Unicode-3.0'
  # onenote_parser (OneNote import), spellbook (spelling), both
  # unmodified; NOTICE and ATTRIBUTION.md say where their source is
  'MPL-2.0'
  # Brazilian Portuguese dictionary (VERO), compiled into notecraft:
  # "LGPLv3 and Mozilla Public License", MPL version unstated
  # (pt_BR.LICENSE.txt)
  'LGPL-3.0-only'
  # Mozilla's root certificates, through webpki-roots (ureq)
  'CDLA-Permissive-2.0'
  # Colour profiles of hayro-interpret (CGATS001Compat, LAB)
  'CC0-1.0'
  # miniaudio, in whisper-cli: MIT-0 or public domain
  'MIT-0'
  # Noto and KaTeX fonts, Cantarell
  'OFL-1.1'
  # Ubuntu Regular, and egui's Ubuntu Light
  'Ubuntu-font-1.0'
  # Twemoji Mozilla: the emoji art (its code is Apache-2.0)
  'CC-BY-4.0'
  # Hack (egui): MIT, with the glyphs of Bitstream Vera Sans Mono
  'Bitstream-Vera'
  # The koala artwork (app icon, About box, update prompt, Welcome
  # notebook): generated with Windows Copilot, outside NoteCraft's
  # license (NOTICE)
  'LicenseRef-NoteCraft-koala-artwork'
  # The AWS, Azure, ChatGPT and Claude logos (stickers): trademarks of
  # their owners, under the owners' brand terms, outside NoteCraft's
  # license (ATTRIBUTION.md)
  'LicenseRef-NoteCraft-brand-logos'
)
# The binaries link glibc and libgcc_s, notecraft libasound (microphone),
# whisper-cli libstdc++ (ELF NEEDED). Windowing, GPU and font libraries
# are dlopen'd, which namcap cannot see: this list follows the library
# names found in the binaries (same on x86_64 and aarch64). D-Bus serves
# the file dialogs (portal) and accessibility. Network access (update
# check, online pictures and videos, translation) trusts the system
# certificate store.
depends=(
  'alsa-lib'
  'ca-certificates'
  'dbus'
  'fontconfig'  # system fonts: egui's fallback, and the font list
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'  # libEGL: OpenGL fallback of wgpu
  'libstdc++'
  'libx11'
  'libxcb'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'  # the window cannot open on X11 without it
  'vulkan-icd-loader'
  'wayland'
)
# Printing runs CUPS's lp and lpstat (craft-print). Send to NoteCraft
# is a CUPS printer whose backend (/usr/lib/cups/backend/notecraft)
# hands each print to the user who printed it. Upstream's deb and rpm
# add that printer and enable notecraft-print.path for every user when
# they install; this package does neither, as Arch packages leave
# system settings and services to the user. File > Options adds the
# printer through pkexec, and the unit for the user who asks.
# Screen clipping runs the first of these tools that is installed:
# gnome-screenshot, spectacle, grim with slurp, flameshot,
# xfce4-screenshooter, maim, scrot. Spelling reads the Hunspell
# dictionaries and MyThes thesauruses in /usr/share; only Brazilian
# Portuguese is built in.
optdepends=(
  'cups: print, and the Send to NoteCraft printer'
  'ffmpeg: record video, play videos, take pictures from the camera'
  'flameshot: screen clipping'
  'gnome-screenshot: screen clipping'
  'gridcraft: open tables and new spreadsheets in GridCraft'
  'grim: screen clipping on wlroots compositors, with slurp'
  'hunspell-dictionary: spelling in other languages'
  'libreoffice: printouts of Office documents'
  'maim: screen clipping'
  'mythes-en: English thesaurus (or another mythes-* package)'
  'noto-fonts-cjk: Japanese letterforms in the Japanese interface'
  'pipewire-alsa: record sound and dictate through PipeWire'
  'polkit: add the Send to NoteCraft printer from File > Options'
  'pulseaudio-alsa: record sound and dictate through PulseAudio'
  'scrot: screen clipping'
  'slurp: screen clipping on wlroots compositors, with grim'
  'spectacle: screen clipping'
  'vulkan-driver: Vulkan rendering (falls back to OpenGL/EGL without one)'
  'xdg-desktop-portal: native open and save dialogs'
  'xdg-utils: open links and folders with xdg-open'
  'xfce4-screenshooter: screen clipping'
  'zenity: open and save dialogs without a desktop portal'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# The upstream binaries keep their symbol tables but carry no debug info:
# makepkg strips them (23 MB less), and !debug skips a debug package
# that would hold no debug info
options=('!debug')
# The crates as pinned by Cargo.lock at v$pkgver: only used for license
# texts that the tarball lacks (egui's Hack and emoji-icon-font, and the
# CDLA of the root certificates)
_epaint_fonts=0.37.0
_webpki_roots=1.0.12
# ATTRIBUTION.md: NOTICE refers to it for the terms of each bundled
# file, but the tarball lacks it
source=(
  "$_pkgname-$pkgver-ATTRIBUTION.md::https://raw.githubusercontent.com/AlienTechSoftware/notecraft/v$pkgver/ATTRIBUTION.md"
  "epaint_default_fonts-$_epaint_fonts.tar.gz::https://static.crates.io/crates/epaint_default_fonts/epaint_default_fonts-$_epaint_fonts.crate"
  "webpki-roots-$_webpki_roots.tar.gz::https://static.crates.io/crates/webpki-roots/webpki-roots-$_webpki_roots.crate"
)
# Upstream signs SHA256SUMS.txt, with a key that is on no keyserver: the
# signature and the sums are checked on each update, not by makepkg
source_x86_64=("$_repo/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$_repo/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums=('8809e8468dfab9a3634b248eef91fc69ccfcd90b236ff0dafdbf61291e806de4'
            'cfc1cc505827f4c23eedc297975a0fd038268d41293f389dd8ff3b574aefab19'
            '7265c9301c16a8711c992c2d8da90ee77ef54b1ed51482d6dfeb00dc756b1297')
sha256sums_x86_64=('e7df86f06e406f32660fe1babfcd34fa2f9c9e43cb7c240cd378dd3000a369df')
sha256sums_aarch64=('43f2a3dbc3cf266fa90c6e4361962155136392b760d12b220f6bbc17a8d64b6b')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"

  # The tarball is already an FHS tree (bin/, lib/, share/); cp -r keeps
  # its modes (755 programs, 700 CUPS backend, 644 data), without the
  # build user as owner
  install -d "$pkgdir/usr"
  cp -r bin lib share "$pkgdir/usr/"
  # whisper-cli is a program: it goes in /usr/lib, and a link stays where
  # NoteCraft looks for it, beside the speech model (../share/notecraft/
  # voice from the notecraft program)
  mv "$pkgdir/usr/share/$_pkgname/voice/whisper-cli" \
    "$pkgdir/usr/lib/$_pkgname/"
  ln -s "../../../lib/$_pkgname/whisper-cli" \
    "$pkgdir/usr/share/$_pkgname/voice/whisper-cli"

  # Licenses that are not plain common texts (copyright notices, font
  # licenses, the dictionary's and the PDF fonts' terms, the speech
  # recognizer's). The Apache-2.0, MPL-2.0 and LGPL-3.0 texts come with
  # the licenses package.
  local _lic="$pkgdir/usr/share/licenses/$pkgname"
  local _doc="share/doc/$_pkgname"
  install -d "$_lic"
  cp -r "$_doc/"{LICENSE-MIT,NOTICE,licenses} \
    "share/$_pkgname/voice/"LICENSE-* "$_lic/"

  cd "$srcdir"
  install -Dm644 "$_pkgname-$pkgver-ATTRIBUTION.md" "$_lic/ATTRIBUTION.md"
  # egui's fonts: Ubuntu Light shares the UFL text of Ubuntu Regular
  local _fonts="epaint_default_fonts-$_epaint_fonts/fonts"
  install -Dm644 "$_fonts/Hack-Regular.txt" "$_lic/egui-Hack.txt"
  install -Dm644 "$_fonts/emoji-icon-font-mit-license.txt" \
    "$_lic/egui-emoji-icon-font-MIT.txt"
  install -Dm644 "webpki-roots-$_webpki_roots/LICENSE" \
    "$_lic/CDLA-Permissive-2.0-webpki-roots.txt"
}
