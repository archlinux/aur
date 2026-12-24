# Maintainer: executter <executter at hotmail dot com>

pkgname=mailcraft-bin
_pkgname=mailcraft
pkgver=0.19.0
pkgrel=1
pkgdesc='Open-source native mail, calendar, contacts and tasks app, Outlook alternative (binary release)'
arch=('x86_64' 'aarch64')
url='https://github.com/UCSLabs/mailcraft'
# The upstream binaries are Rust programs: every crate is linked
# statically. Inventory: the crates whose source paths the binaries
# embed, with their crates.io licenses, completed from Cargo.lock for
# the crates that leave no path (Linux targets, non-dev dependencies),
# the fonts compiled into mailcraft (mailcraft-cli has only Inter and
# JetBrains Mono, for the PDFs it prints), the spelling dictionary
# compiled into both, and the logo of mailcraft's About box. A crate
# that offers MIT or Apache-2.0 adds nothing; only the other terms are
# listed. Left out: webpki-root-certs
# (CDLA-Permissive-2.0, browser and Android builds only), clipboard-win
# and error-code (BSL-1.0, Windows only), colored (MPL-2.0, test
# tooling only), the uniffi crates (MPL-2.0, mobile app only).
license=(
  # MailCraft
  'MIT OR Apache-2.0'
  # Crates with no choice: MIT only, or Apache-2.0 only (accesskit_winit,
  # codespan-reporting, unicode-general-category, ring, cryptoki)
  'MIT'
  'Apache-2.0'
  # tiny-skia, encoding_rs (WHATWG data), subtle; curve25519-dalek,
  # ed25519-dalek, x25519-dalek and cx448 (OpenPGP)
  'BSD-3-Clause'
  # arrayref (tiny-skia)
  'BSD-2-Clause'
  # ring, rustls-webpki, untrusted, libloading
  'ISC'
  # foldhash (hashbrown, glifo)
  'Zlib'
  # ksni (system tray icon)
  'Unlicense'
  # Windows time zone names restated from the Unicode CLDR (crates/time);
  # yoke and zerofrom (read-fonts)
  'Unicode-3.0'
  # Inter, Source Sans 3, JetBrains Mono, and Noto Emoji (egui)
  'OFL-1.1'
  # Ubuntu Light (egui)
  'Ubuntu-font-1.0'
  # Hack (egui): MIT, with the glyphs of Bitstream Vera Sans Mono
  'Bitstream-Vera'
  # US English dictionary (crates/spell): the SCOWL word list, under
  # Kevin Atkinson's notice (close to HPND-sell-variant, outside its
  # matching guidelines), and the affix file from Geoff Kuenning's Ispell
  'LicenseRef-SCOWL'
  'BSD-Mark-Modifications'
  # UCS Labs monogram (About box): trademark, all rights reserved, not
  # covered by MailCraft's own terms (TRADEMARKS.md)
  'LicenseRef-UCS-Labs-trademarks'
)
# The binaries link only glibc and libgcc_s (ELF NEEDED). Windowing,
# GPU and D-Bus libraries are dlopen'd, which namcap cannot see: this
# list follows the library names found in the binaries (same on x86_64
# and aarch64). No libXrandr among them, unlike upstream's nfpm.yaml.
depends=(
  'ca-certificates'  # TLS roots, and the roots trusted for mail (S/MIME)
  'dbus'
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
# An attachment opens with gio open, once gio info has told its kind
# from the shared MIME database (glib2 does not depend on it). kde-open
# is tried only where gio is missing, which kde-cli-tools rules out
# (qt6-base needs glib2). xdg-open never opens a file, but it comes
# first for links, the sign-in pages and the data folder. gio open
# stands in where it is missing, yet only xdg-open hands the browser
# the window's activation token, which brings the browser to the front.
# Printing runs CUPS's lp and lpstat, which come with cups, not with
# libcups; Save as PDF needs neither. GNOME Online Accounts is asked
# over D-Bus, with no GNOME library.
# The keys of the encrypted mailbox (File > Info > Encryption, off by
# default) and of the private part of the settings are kept in the
# Secret Service: without one, MailCraft refuses to encrypt the mailbox
# and leaves the settings in plain text.
# The scripts the bundled fonts lack come from system fonts that
# MailCraft looks up by file name, without fontconfig (FALLBACK_FACES
# in crates/engine/src/system_fonts.rs), on screen and in print: any
# other CJK font is not seen. noto-fonts and noto-fonts-cjk ship the
# first names of its lists; adobe-source-han-sans-otc-fonts ships
# SourceHanSans.ttc, not among them. DejaVu Sans, the last resort, has
# Hebrew, Georgian and Arabic, but neither CJK, Thai nor Devanagari.
optdepends=(
  'cups: print on the system printers (File > Print)'
  'glib2: open attachments with gio'
  'gnome-online-accounts: import mail accounts set up in GNOME (File > Info)'
  'gnupg: OpenPGP keys kept in GnuPG'
  'noto-fonts: Hebrew and Georgian interface, Arabic, Thai and Devanagari text'
  'noto-fonts-cjk: Japanese interface, Chinese, Japanese and Korean text'
  'opensc: S/MIME keys on smart cards and USB tokens (PKCS#11)'
  'org.freedesktop.secrets: remember sign-ins, encrypt the mailbox and private settings (e.g. gnome-keyring)'
  'pdfcraft: preview PDF attachments (off by default)'
  'photocraft: preview image attachments (off by default)'
  'shared-mime-info: tell attachment kinds apart, needed to open them'
  'vulkan-driver: Vulkan rendering (falls back to OpenGL/EGL without one)'
  'xdg-desktop-portal: native open and save dialogs'
  'xdg-utils: open links, sign-in pages and the data folder with xdg-open'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# Keep the upstream binaries as released (already stripped, no debug info)
options=('!strip' '!debug')
_raw="https://raw.githubusercontent.com/UCSLabs/$_pkgname/v$pkgver"
# egui's font crate as pinned by Cargo.lock at v$pkgver: only used for
# the license texts of the fonts it compiles into mailcraft.
_epaint_fonts=0.37.0
source=(
  "$_pkgname-$pkgver-OFL-Inter.txt::$_raw/assets/fonts/OFL-Inter.txt"
  "$_pkgname-$pkgver-OFL-SourceSans3.txt::$_raw/assets/fonts/OFL-SourceSans3.txt"
  "$_pkgname-$pkgver-OFL-JetBrainsMono.txt::$_raw/assets/fonts/OFL-JetBrainsMono.txt"
  "$_pkgname-$pkgver-TRADEMARKS.md::$_raw/TRADEMARKS.md"
  "epaint_default_fonts-$_epaint_fonts.tar.gz::https://static.crates.io/crates/epaint_default_fonts/epaint_default_fonts-$_epaint_fonts.crate"
)
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums=('262481e844521b326f5ecd053e59b98c8b2da78c8ee1bdbb6e8174305e54935a'
            '56af9b9c6715597e458284a474dc118a50a4150e9d547c70f7b4a33c3e6a9328'
            'a76abf002c49097d146e86740a3105a5d00450b1592e820a1109a8c5680cd697'
            '4df00358549b17eddf9297178ab3ec1475f62da3cf11b0fb1fd400203c7f0e17'
            'cfc1cc505827f4c23eedc297975a0fd038268d41293f389dd8ff3b574aefab19')
sha256sums_x86_64=('8f6bfa75e051297578236c586096dfd519d4f5f26c5ac35829190635119fce5e')
sha256sums_aarch64=('936070b46e5078e203862186d089c5a16298d671d73209ed9a5debfd7f3def97')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"

  # The tarball is already an FHS tree (bin/, share/); cp -r keeps its
  # modes (755 binaries, 644 data)
  install -d "$pkgdir/usr"
  cp -r bin share "$pkgdir/usr/"

  # Licenses that are not plain common texts (copyright notices, font
  # licenses, the dictionary's README with the SCOWL and Ispell terms,
  # the trademark notice). The Apache-2.0 text comes with the licenses
  # package.
  local _lic="$pkgdir/usr/share/licenses/$pkgname" _file
  for _file in LICENSE-MIT NOTICE LICENSE-en_US-dictionary.txt; do
    install -Dm644 "share/doc/$_pkgname/$_file" "$_lic/$_file"
  done

  cd "$srcdir"
  for _file in OFL-Inter.txt OFL-SourceSans3.txt OFL-JetBrainsMono.txt \
    TRADEMARKS.md; do
    install -Dm644 "$_pkgname-$pkgver-$_file" "$_lic/$_file"
  done
  # egui's fonts: the Noto Emoji copyright line is in NOTICE
  local _fonts="epaint_default_fonts-$_epaint_fonts/fonts"
  install -Dm644 "$_fonts/OFL.txt" "$_lic/egui-NotoEmoji-OFL.txt"
  install -Dm644 "$_fonts/UFL.txt" "$_lic/egui-Ubuntu-UFL.txt"
  install -Dm644 "$_fonts/Hack-Regular.txt" "$_lic/egui-Hack.txt"
  install -Dm644 "$_fonts/emoji-icon-font-mit-license.txt" \
    "$_lic/egui-emoji-icon-font-MIT.txt"
}
