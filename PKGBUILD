# Maintainer: Seu Nome <sjrduarte at gmail dot com>

pkgname=bimcraft-bin
_pkgname=bimcraft
pkgver=1.0.0_pre.1
# pkgver can't contain '-': upstream's tag/file names use 1.0.0-pre.1
_pkgver=${pkgver//_/-}
pkgrel=1
# Version of egui's default-font crate that upstream's Cargo.lock pins for this release
_epaint_fonts=0.36.2
pkgdesc='Open-source building information modeling: plans, sections, 3D, schedules and IFC (prebuilt binaries)'
arch=('x86_64' 'aarch64')
url='https://github.com/IPedrax/BIMCraft'
# BIMCraft itself is MIT OR Apache-2.0; the rest covers the crates linked into the
# binary and the fonts it embeds (IBM Plex, Cantarell, egui's Noto Emoji, Ubuntu Light, Hack)
license=('MIT OR Apache-2.0' 'MIT' 'Apache-2.0' 'BSD-3-Clause' 'IJG' 'ISC' 'MPL-2.0'
         'Unicode-3.0' 'OFL-1.1' 'Ubuntu-font-1.0' 'Bitstream-Vera')
# The binary links only libgcc_s/libc/libm; the rest is loaded at run time
depends=(
  'glibc'
  'libgcc'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libx11'
  'libxcursor'
  'libxi'
  'libglvnd'
  'vulkan-icd-loader'
  'hicolor-icon-theme'
)
optdepends=(
  'wayland: native Wayland windows'
  'mesa: OpenGL drivers'
  'vulkan-driver: Vulkan rendering (falls back to OpenGL/EGL without one)'
  'xdg-desktop-portal: file dialogs'
  'dbus: file dialogs through the portal'
  'zenity: open and save dialogs when no portal is available'
  'xdg-utils: open links with xdg-open'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("epaint_default_fonts-$_epaint_fonts.tar.gz::https://static.crates.io/crates/epaint_default_fonts/epaint_default_fonts-$_epaint_fonts.crate")
source_x86_64=("$url/releases/download/v$_pkgver/$_pkgname-$_pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$_pkgver/$_pkgname-$_pkgver-linux-aarch64.tar.gz")
sha256sums=('773fa9c96dd0dbef887e39d0ed6177f141cce4d68e6041df77570aa3702dfa13')
sha256sums_x86_64=('d6932c555aab7c6e7761823033fe81e1fb4cb2598283f40a165b3a50da2ae34f')
sha256sums_aarch64=('db06e847d33d9e6e182a43fa37ed46ec1ba8001a0039411a7892a56a48e81898')

package() {
  cd "$_pkgname-$_pkgver-linux-$CARCH"

  # The tarball is already a /usr tree: bin/ and share/
  install -d "$pkgdir/usr"
  cp -dr --no-preserve=ownership bin share "$pkgdir/usr/"

  # Normalise permissions
  find "$pkgdir/usr" -type d -exec chmod 0755 {} +
  find "$pkgdir/usr" -type f -perm /111 -exec chmod 0755 {} +
  find "$pkgdir/usr" -type f ! -perm /111 -exec chmod 0644 {} +

  # Licenses where Arch expects them
  local _l="$pkgdir/usr/share/licenses/$pkgname" _d
  install -Dm644 -t "$_l" \
    share/doc/bimcraft/LICENSE-APACHE \
    share/doc/bimcraft/LICENSE-MIT \
    share/doc/bimcraft/NOTICE

  # Fonts BIMCraft embeds (IBM Plex Sans and Mono)
  for _d in share/doc/bimcraft/fonts/*/; do
    install -Dm644 "$_d/OFL.txt" "$_l/fonts/$(basename "$_d")/OFL.txt"
  done

  # Fonts egui embeds
  local _f="$srcdir/epaint_default_fonts-$_epaint_fonts/fonts"
  install -Dm644 "$_f/OFL.txt" "$_l/egui-NotoEmoji-OFL.txt"
  install -Dm644 "$_f/UFL.txt" "$_l/egui-Ubuntu-UFL.txt"
  install -Dm644 "$_f/Hack-Regular.txt" "$_l/egui-Hack.txt"
  install -Dm644 "$_f/emoji-icon-font-mit-license.txt" "$_l/egui-emoji-icon-font-MIT.txt"
}
