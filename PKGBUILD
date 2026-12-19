# Maintainer: executter <executter at hotmail dot com>

pkgname=albumcraft-bin
_pkgname=albumcraft
pkgver=1.4.0
pkgrel=1
pkgdesc='Fast, simple photo organizer with a non-destructive editor (binary release)'
arch=('x86_64')
url='https://github.com/kbarni/AlbumCraft'
# The upstream program is a Rust binary: every crate is linked
# statically. Inventory: the crates whose source paths the binary
# embeds, with their crates.io licenses, completed from Cargo.lock for
# the crates that leave no path (Linux target, non-dev dependencies),
# the fonts, icons, map data and colour profiles compiled into it, and
# the libraries upstream ships beside it: FFmpeg and dav1d (videos),
# and ONNX Runtime (AI features), with the parts of its third-party
# notices found in the library. A crate that offers MIT or Apache-2.0
# adds nothing; only the other terms are listed. Left out:
# clipboard-win and error-code (BSL-1.0, Windows only), aws-lc-rs,
# aws-lc-sys and verifysign (Windows printing only), exr, ravif and
# rav1e (image features not linked), jpeg-encoder (IJG, not linked),
# libfuzzer-sys, bindgen and hmac-sha256 (build and test tooling).
# Embedded fonts: egui's Ubuntu Light and Hack and its five egui-icons
# glyphs, a subset of Material Symbols, and Cantarell (title bar drawn
# on Wayland by sctk-adwaita), whose notices are in the font itself.
# Noto Emoji, which NOTICE names, is not in the binary.
license=(
  # AlbumCraft, and the craft-libs crates it builds on
  'MIT OR Apache-2.0'
  # Crates with no choice: MIT only, or Apache-2.0 only (winit, cpal,
  # tokenizers, ab_glyph_rasterizer, accesskit_winit, codespan-reporting,
  # spm_precompiled, unicode-general-category, ring); Fluent UI icons
  # and the YuNet face detector (MIT); Material Symbols (Apache-2.0);
  # ONNX Runtime with Microsoft GSL, nlohmann/json and SafeInt (MIT),
  # ONNX, Abseil and FlatBuffers (Apache-2.0)
  'MIT'
  'Apache-2.0'
  # tiny-skia, encoding_rs (WHATWG data), subtle, brotli-decompressor
  # with alloc-no-stdlib and alloc-stdlib; Protocol Buffers and RE2
  # (ONNX Runtime)
  'BSD-3-Clause'
  # arrayref (tiny-skia); dav1d (AV1 videos); cpuinfo (ONNX Runtime)
  'BSD-2-Clause'
  # ring, rustls-webpki, untrusted (HTTPS), libloading (ONNX Runtime)
  'ISC'
  # foldhash (hashbrown), slotmap, zlib-rs
  'Zlib'
  # ICU crates (idna, for server addresses)
  'Unicode-3.0'
  # symphonia (sound of slideshows) and option-ext (dirs), both
  # unmodified, from crates.io; Eigen (ONNX Runtime)
  'MPL-2.0'
  # FFmpeg's libavcodec, libavformat, libavutil, libswscale and
  # libswresample, built without FFmpeg's GPL and non-free parts
  'LGPL-2.1-or-later'
  # ffmpeg-next and ffmpeg-sys-next (Rust bindings of FFmpeg)
  'WTFPL'
  # Boost.Mp11 (ONNX Runtime)
  'BSL-1.0'
  # SQLite (ONNX Runtime): public domain, with its blessing
  'blessing'
  # Mozilla's root certificates, through webpki-roots (ureq)
  'CDLA-Permissive-2.0'
  # The CMYK proofing profiles of craft-cms
  'CC0-1.0'
  # GeoNames world cities (map); Natural Earth's land, lakes and
  # borders are in the public domain
  'CC-BY-4.0'
  # Cantarell
  'OFL-1.1'
  # Ubuntu Light (egui)
  'Ubuntu-font-1.0'
  # Hack (egui): MIT, with the glyphs of Bitstream Vera Sans Mono
  'Bitstream-Vera'
)
# The binary links glibc, libasound and the FFmpeg libraries it carries
# in /usr/lib/albumcraft, which need only glibc; ONNX Runtime, loaded
# from there with dlopen, needs libstdc++ and libgcc_s (ELF NEEDED).
# Windowing, GPU and font libraries are dlopen'd, which namcap cannot
# see: this list follows the library names found in the binary. No
# libXrandr among them, unlike upstream's nfpm.yaml. D-Bus serves the
# file dialogs (portal), accessibility, colord and Show in Folder
# (dbus-send). The update check trusts the system certificate store;
# online maps, Immich and the AI model downloads use built-in roots.
depends=(
  'alsa-lib'
  'ca-certificates'
  'dbus'
  'fontconfig'  # system fonts: egui's fallback for missing characters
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
# Printing speaks IPP to the CUPS socket, and falls back on CUPS's
# lpstat, lpoptions and lp. The monitor's colour profile comes from
# colord, or from X11's _ICC_PROFILE; the printers' from colord, where
# CUPS registers them. Movie export encodes with the bundled FFmpeg
# libraries: upstream's ffmpeg suggestion (deb) only serves its tests.
# Show in Folder asks the file manager over D-Bus, and opens the folder
# with xdg-open where none answers.
optdepends=(
  'colord: colour profiles of the monitor and printers'
  'cups: print'
  'pipewire-alsa: sound of videos and slideshows through PipeWire'
  'pulseaudio-alsa: sound of videos and slideshows through PulseAudio'
  'vulkan-driver: Vulkan rendering (falls back to OpenGL/EGL without one)'
  'xdg-desktop-portal: native open and save dialogs'
  'xdg-utils: open links and folders with xdg-open, e-mail pictures with xdg-email'
  'zenity: open and save dialogs without a desktop portal'
)
makedepends=('patchelf')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# The upstream files carry no debug info, and all but libdav1d are
# stripped: makepkg strips its symbol table (0.9 MB less), and !debug
# skips a debug package that would hold no debug info
options=('!debug')
_raw="https://raw.githubusercontent.com/kbarni/AlbumCraft/v$pkgver"
# The crates as pinned by Cargo.lock at v$pkgver: only used for license
# texts that the .deb lacks (egui's Ubuntu Light, Hack and egui-icons,
# and the CDLA of the root certificates)
_epaint_fonts=0.37.0
_webpki_roots=1.0.11
source=(
  "$_pkgname-$pkgver-LICENSE-FluentUI.txt::$_raw/assets/icons/LICENSE"
  "$_pkgname-$pkgver-LICENSE-YuNet.txt::$_raw/crates/albumcraft-ai/networks/LICENSE-YuNet"
  "epaint_default_fonts-$_epaint_fonts.tar.gz::https://static.crates.io/crates/epaint_default_fonts/epaint_default_fonts-$_epaint_fonts.crate"
  "webpki-roots-$_webpki_roots.tar.gz::https://static.crates.io/crates/webpki-roots/webpki-roots-$_webpki_roots.crate"
)
# The sums match upstream's SHA256SUMS.txt, which is not signed
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.deb")
sha256sums=('69bc45dc42b9acb96a69823adbc6ae538374e3c0bde169b855b32c48eaaef52f'
            'c83b8120c50ccbd4c4f96edf53141bdd566ebb8f8e9227e415326aa1b1aba958'
            'cfc1cc505827f4c23eedc297975a0fd038268d41293f389dd8ff3b574aefab19'
            'f5f280bbb2b287bc8e7de7e3852945a0ff50d1bbcb5ed42b6c7a568c546df171')
sha256sums_x86_64=('3071b11e34d6907ca9c75d7d5b1f4954dba322ca704b07972ac93bfdf53a79b1')

package() {
  # The .deb's tree, as is: the program in /usr/bin, and the libraries
  # it carries (FFmpeg, dav1d, ONNX Runtime) in /usr/lib/albumcraft,
  # where it looks for them. The built-in update leaves this copy to
  # pacman: it replaces only upstream's own packages.
  bsdtar -xf data.tar.gz -C "$pkgdir"
  # The program's RUNPATH also names the library folder of upstream's
  # build machine (/home/runner/...), searched before the system's
  # folders: keep only /usr/lib/albumcraft, as upstream does for its
  # AppImage
  patchelf --set-rpath '$ORIGIN/../lib/albumcraft' \
    "$pkgdir/usr/bin/$_pkgname"

  # Licenses that are not plain common texts (copyright notices, ONNX
  # Runtime's third-party notices, dav1d's terms, those of the icons and
  # the face detector). The Apache-2.0 and LGPL-2.1 texts come with the
  # licenses package.
  local _lic="$pkgdir/usr/share/licenses/$pkgname"
  local _doc="$pkgdir/usr/share/doc/$_pkgname"
  install -d "$_lic"
  cp "$_doc/"{LICENSE-MIT,NOTICE,LICENSE-ONNXRuntime} \
    "$_doc/"{ThirdPartyNotices-ONNXRuntime.txt,dav1d-COPYING} "$_lic/"
  install -m644 "$_pkgname-$pkgver-LICENSE-FluentUI.txt" \
    "$_lic/LICENSE-FluentUI-icons"
  install -m644 "$_pkgname-$pkgver-LICENSE-YuNet.txt" "$_lic/LICENSE-YuNet"
  # egui's fonts: egui-icons is a subset of emoji-icon-font
  local _fonts="epaint_default_fonts-$_epaint_fonts/fonts"
  install -m644 "$_fonts/UFL.txt" "$_lic/egui-Ubuntu-UFL.txt"
  install -m644 "$_fonts/Hack-Regular.txt" "$_lic/egui-Hack.txt"
  install -m644 "$_fonts/emoji-icon-font-mit-license.txt" \
    "$_lic/egui-icons-MIT.txt"
  install -m644 "webpki-roots-$_webpki_roots/LICENSE" \
    "$_lic/CDLA-Permissive-2.0-webpki-roots.txt"
}
