# Maintainer: executter <executter at hotmail dot com>

pkgname=stencilcraft-bin
_pkgname=stencilcraft
pkgver=0.1.1
pkgrel=1
pkgdesc='Open-source cutting preparation app for laser, vinyl and blade cutters (binary release)'
arch=('x86_64' 'aarch64')
url='https://getartcraft.com/apps/stencilcraft'
_repo='https://github.com/storytold/stencilcraft'
# The upstream binaries are Rust programs: every crate is linked
# statically. Inventory: the crates whose source paths the binaries
# embed, with their crates.io licenses, completed from Cargo.lock for
# the crates that leave no path (Linux targets, non-dev dependencies),
# and the fonts, icons and data compiled into stencilcraft
# (stencilcraft-cli has only the craft-fonts faces and the PDF data
# among them). A crate that offers MIT or Apache-2.0 adds
# nothing; only the other terms are listed. Left out: clipboard-win and
# error-code (BSL-1.0, Windows only); serialport (serial cutters),
# xcap and libwayshot-xcap (screen capture), ureq, rustls, ring and
# webpki-roots (HTTPS), notify, inotify and xxhash-rust (file watching),
# none of them in these builds. Embedded fonts: Inter Regular and
# SemiBold (craft-libs), egui's Ubuntu Light and Hack, egui-icons (five glyphs of
# emoji-icon-font), Cantarell (the Wayland title bar of sctk-adwaita),
# the craft-fonts faces, and Foxit's substitutes for the standard PDF
# fonts (hayro-interpret); LXGW WenKai Lite, whose OFL text upstream
# also ships in share/doc/stencilcraft, is not in these builds. No
# ArtCraft brand mark is embedded; the app icon is MIT OR Apache-2.0
# (ASSETS.md).
license=(
  # StencilCraft, and the craft-libs and VectorCraft crates it builds on
  # (git dependencies)
  'MIT OR Apache-2.0'
  # Crates with no choice: MIT only, or Apache-2.0 only; emoji-icon-font
  # (egui-icons); the Phosphor and Tabler icons (MIT), the IBM Carbon
  # icons (Apache-2.0); the palettes of craft-libs' Gruvbox, Nord, One
  # Dark, Solarized and Tokyo Night themes (MIT)
  'MIT'
  'Apache-2.0'
  # exr, lebe (OpenEXR images); tiny-skia; alloc-no-stdlib,
  # alloc-stdlib (brotli-decompressor); the WHATWG tables of encoding_rs;
  # PDF import: the Foxit fonts (PDFium) and Adobe's CMaps
  'BSD-3-Clause'
  # bluer (Bluetooth LE cutters); arrayref (tiny-skia)
  'BSD-2-Clause'
  # libloading (dlopen of the windowing, GPU and font libraries); the
  # Lucide icons (some derived from Feather, MIT)
  'ISC'
  # foldhash (hashbrown), slotmap, zlib-rs (flate2's Deflate)
  'Zlib'
  # ICU crates (collation, segmentation, number formatting),
  # unicode-normalization
  'Unicode-3.0'
  # option-ext (dirs, for the settings folder), unmodified
  'MPL-2.0'
  # jpeg-encoder (JPEG export): its forward DCT comes from libjpeg-turbo;
  # NOTICE makes the statement IJG asks for
  'IJG'
  # The ICC profiles of krilla (PDF export) and hayro-interpret
  'CC0-1.0'
  # Inter; Cantarell (sctk-adwaita); the craft-fonts faces
  'OFL-1.1'
  # Ubuntu Light (egui)
  'Ubuntu-font-1.0'
  # Hack (egui): MIT, with the glyphs of Bitstream Vera Sans Mono
  'Bitstream-Vera'
  # US English word list of craft-text (spell checking), under Kevin
  # Atkinson's notice
  'LicenseRef-SCOWL'
)
# The binaries link glibc, libgcc_s and libdbus-1 (ELF NEEDED; D-Bus
# reaches BlueZ for Bluetooth LE cutters, and the desktop portal).
# Windowing, GPU and fontconfig are dlopen'd, which namcap cannot see:
# this list follows the library names found in the binaries. USB
# cutters are driven through usbfs (nusb): no libusb.
depends=(
  'dbus'
  'fontconfig'  # system fonts for text, and Find Font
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
# The interface draws the scripts that Inter and egui's fonts lack with
# installed fonts, not with the craft-fonts faces: CJK through fc-match,
# then known paths; the others by file name, Noto first (craft-libs,
# crates/ui-contract/src/fonts/on_demand). File > Show in Folder asks
# the file manager with dbus-send (dbus), then runs xdg-open.
optdepends=(
  'bluez: connect to cutters over Bluetooth LE'
  'noto-fonts: Arabic, Hebrew, Georgian, Thai and Indic scripts in the interface'
  'noto-fonts-cjk: Chinese, Japanese and Korean in the interface'
  'vulkan-driver: Vulkan rendering (falls back to OpenGL/EGL without one)'
  'xdg-desktop-portal: native open and save dialogs'
  'xdg-utils: open links, and folders when no file manager answers'
  'zenity: open and save dialogs without a desktop portal'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# Keep the upstream binaries as released (already stripped, no debug info)
options=('!strip' '!debug')
_raw="https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver"
# The storytold fork of egui in upstream's Cargo.lock: only used for the
# license texts of the fonts it compiles into stencilcraft
_egui_rev=3825167ffcd80f99c1c72993f084d7cd86c50ba9
_egui_fonts="https://raw.githubusercontent.com/storytold/egui/$_egui_rev/crates/epaint_default_fonts/fonts"
# craft-libs in upstream's Cargo.lock: only used for the license texts of
# the fonts, icons, themes and data it compiles into stencilcraft
_libs_rev=875531c29b68d98190d976ccb577536f03c908c8
_libs="https://raw.githubusercontent.com/storytold/craft-libs/$_libs_rev"
# The machine catalogue, from which the udev rule is generated; the
# license texts that the tarball lacks: egui's fonts, Cantarell as
# sctk-adwaita 0.10.1 embeds it (the 2011 release, by its copyright),
# and what comes from craft-libs
source=(
  "$_pkgname-$pkgver-machines.toml::$_raw/crates/machine/machines.toml"
  "egui-$_egui_rev-UFL.txt::$_egui_fonts/UFL.txt"
  "egui-$_egui_rev-Hack-Regular.txt::$_egui_fonts/Hack-Regular.txt"
  "egui-$_egui_rev-emoji-icon-font-mit-license.txt::$_egui_fonts/emoji-icon-font-mit-license.txt"
  "cantarell-fonts-0.0.7-COPYING::https://raw.githubusercontent.com/GNOME/cantarell-fonts/0.0.7/COPYING"
  "craft-libs-$_libs_rev-OFL-inter.txt::$_libs/crates/ui-contract/fonts/inter/OFL.txt"
  "craft-libs-$_libs_rev-LICENSE-lucide.txt::$_libs/crates/ui-contract/icons/lucide/LICENSE"
  "craft-libs-$_libs_rev-LICENSE-phosphor.txt::$_libs/crates/ui-contract/icons/phosphor/LICENSE"
  "craft-libs-$_libs_rev-LICENSE-carbon.txt::$_libs/crates/ui-contract/icons/carbon/LICENSE"
  "craft-libs-$_libs_rev-LICENSE-tabler.txt::$_libs/crates/ui-contract/icons/tabler/LICENSE"
  "craft-libs-$_libs_rev-LICENSE-SCOWL.txt::$_libs/crates/text/assets/spell/LICENSE-SCOWL.txt"
  "craft-libs-$_libs_rev-LICENSE-foxit-fonts.txt::$_libs/vendor/hayro-interpret/assets/LICENSE_FOXIT"
  "craft-libs-$_libs_rev-LICENSE-adobe-cmaps.txt::$_libs/vendor/hayro-cmap/assets/LICENSE.txt"
  "craft-libs-$_libs_rev-LICENSE-gruvbox.txt::$_libs/licenses/gruvbox/LICENSE.txt"
  "craft-libs-$_libs_rev-LICENSE-nord.txt::$_libs/licenses/nord/LICENSE.txt"
  "craft-libs-$_libs_rev-LICENSE-one-dark-syntax.txt::$_libs/licenses/one-dark/one-dark-syntax-LICENSE.txt"
  "craft-libs-$_libs_rev-LICENSE-one-dark-ui.txt::$_libs/licenses/one-dark/one-dark-ui-LICENSE.txt"
  "craft-libs-$_libs_rev-LICENSE-solarized.txt::$_libs/licenses/solarized/LICENSE.txt"
  "craft-libs-$_libs_rev-LICENSE-tokyo-night.txt::$_libs/licenses/tokyo-night/LICENSE.txt"
)
# Upstream signs the tarballs, but its key is on no keyserver: the
# signatures are checked on each update, not by makepkg
source_x86_64=("$_repo/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$_repo/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums=('cf640c4f8ce1d48e2bc4bc447f794514c05ecc91061398bcec69d537ad6597e8'
            '2f0015108d68627bd788d313f529c21ff4da2c2c42a5e1f3883acc83480f9002'
            '47c0cccbeec7e8614548cc485588b28149e7874188df5f41b36efebcee285c87'
            'b9d2c1d909aa149996fd4c91dcb92b2362a04431640c1d200959da94caf8cde1'
            '7bb92a19f8f5485713f6e96a8331289b3aae49e8e44e7cad58b567e03be16d76'
            '262481e844521b326f5ecd053e59b98c8b2da78c8ee1bdbb6e8174305e54935a'
            'b495047bd93a9b06913511076f504daba17d5bbeb3e0650f3bb53a4220329c57'
            'b5b1f1da112d18ea2147decfd48ddc1bf2b5aeb6c265381579340e95b15a2bb2'
            '037b3e9eaff51477b270e9082f54b99175e4dd893548654f00995045b68294b8'
            'b740a1d46122672da62833e97f7e7c8a13fa85cbc7445b584b297cc00dde93db'
            'c13a7cdbc6f3ea13a7eb8f699fa860d1dab661804cbad73610ae265444317aaf'
            'b578cdd2345840ada550bd12519533812320d5f1d21cf4c1c7e1b1b0a31c98b7'
            '742665db9c8e1bc72603c6d319ca3e90b83bd6d95202f0cd4ef11068a07a9c29'
            '4a1477abfe77042cc01103d9bb1af117de6c536207df84ee6d9fcd1253382de6'
            '25ac8188d670bd2ad2ce2f4f55ab88573010ee9f7a4502543cb1eea1e2274f8a'
            'e1bd6bab503e4d7990504df1e646f6e7465a9096648304335e4c0b55c88f1f54'
            'd5af8fc171f6f600c0ab4e7597dca398dda80dbe6821ce01cef78e859e7a00f8'
            '494aefdabf86acce06bd63001ad8aedad4ee38da23509d3f917d95aa3368b9a6'
            'e3f5d0d772cda0f4f67405696f15a0f335460a2b3944eff40f00675aadacb31b')
sha256sums_x86_64=('4aa994f8d767f2621b50035d128fad9d424b00945b1591e2132136441d604d36')
sha256sums_aarch64=('a01a0be9dd29f9b82982a186c5dbdfe7697b0898d2951d37c31c969497fa04ba')

build() {
  # The udev rule that upstream's packaging/linux/grant-cutter-access.sh
  # installs by hand: the active desktop session gets raw USB access to
  # the cutters of the catalogue (uaccess, through systemd-logind). Like
  # the script, only exact vendor:product assignments are accepted.
  awk '
    /^[[:space:]]*usb[[:space:]]*=/ {
      if ($0 !~ /^[[:space:]]*usb = "[0-9a-fA-F]{4}:[0-9a-fA-F]{4}"[[:space:]]*$/) {
        print "unexpected usb line: " $0 > "/dev/stderr"; bad = 1; exit 1
      }
      split($0, f, "\""); ids[tolower(f[2])] = 1
    }
    END {
      if (bad || length(ids) == 0) exit 1
      print "# USB access to the cutters of StencilCraft'"'"'s machine catalogue"
      print "# (crates/machine/machines.toml), for the active desktop session."
      n = asorti(ids, sorted)
      for (i = 1; i <= n; i++) {
        split(sorted[i], id, ":")
        printf "SUBSYSTEM==\"usb\", ENV{DEVTYPE}==\"usb_device\", ATTR{idVendor}==\"%s\", ATTR{idProduct}==\"%s\", TAG+=\"uaccess\"\n", id[1], id[2]
      }
    }' "$_pkgname-$pkgver-machines.toml" > 70-stencilcraft-cutters.rules
}

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"

  # The tarball is already an FHS tree (bin/, share/); cp -r keeps its
  # modes (755 binaries, 644 data), without the build user as owner
  install -d "$pkgdir/usr"
  cp -r bin share "$pkgdir/usr/"

  install -Dm644 "$srcdir/70-stencilcraft-cutters.rules" \
    "$pkgdir/usr/lib/udev/rules.d/70-stencilcraft-cutters.rules"

  # Licenses that are not plain common texts (copyright notices, font,
  # icon and data licenses; NOTICE carries the IJG statement). The
  # Apache-2.0, CC0-1.0 and MPL-2.0 texts come with the licenses package.
  local _lic="$pkgdir/usr/share/licenses/$pkgname"
  local _doc="share/doc/$_pkgname"
  install -Dm644 -t "$_lic" "$_doc/"{LICENSE-MIT,NOTICE} \
    "$_doc/"OFL-{biz-ud-mincho,biz-ud-pgothic,nanum-gothic,shippori-mincho}.txt \
    "$_doc/"OFL-noto-sans-{arabic,cjk-sc,devanagari,georgian,hebrew}.txt \
    "$_doc/"OFL-noto-sans-{symbols,symbols-2,thai}.txt

  cd "$srcdir"
  install -Dm644 "egui-$_egui_rev-UFL.txt" "$_lic/UFL-1.0-Ubuntu-font.txt"
  install -Dm644 "egui-$_egui_rev-Hack-Regular.txt" "$_lic/LICENSE-Hack.txt"
  install -Dm644 "egui-$_egui_rev-emoji-icon-font-mit-license.txt" \
    "$_lic/LICENSE-emoji-icon-font.txt"
  install -Dm644 cantarell-fonts-0.0.7-COPYING "$_lic/OFL-cantarell.txt"
  local _file
  for _file in OFL-inter LICENSE-{lucide,phosphor,carbon,tabler} \
    LICENSE-{SCOWL,foxit-fonts,adobe-cmaps} \
    LICENSE-{gruvbox,nord,one-dark-syntax,one-dark-ui} \
    LICENSE-{solarized,tokyo-night}; do
    install -Dm644 "craft-libs-$_libs_rev-$_file.txt" "$_lic/$_file.txt"
  done
}
