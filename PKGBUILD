# Maintainer: Sebastian Korotkiewicz <skorotkiewicz@gmail.com>
pkgname=lightcraft-bin
_pkgname=${pkgname%-bin}
pkgver=0.23.0
pkgrel=2
pkgdesc='Photo library and non-destructive raw development (prebuilt binaries)'
arch=('x86_64' 'aarch64')
url="https://github.com/storytold/$_pkgname"
license=('MIT' 'Apache-2.0' 'OFL-1.1' 'LicenseRef-ArtCraft-brand'
         'BSD-3-Clause' 'Unicode-3.0' 'Zlib' 'Ubuntu-font-1.0' 'Bitstream-Vera'
         'ISC' 'IJG' 'BSD-2-Clause' 'CC-BY-4.0')
depends=('glibc' 'libgcc' 'hicolor-icon-theme' 'libxkbcommon' 'libxkbcommon-x11'
         'libx11' 'libxcursor' 'libxi' 'wayland'
         'libglvnd' 'vulkan-icd-loader' 'dbus')
optdepends=('vulkan-driver: hardware-accelerated Vulkan rendering'
            'xdg-desktop-portal: native file dialogs'
            'xdg-utils: open external links'
            'zenity: file dialogs when no desktop portal is available'
            'cups: printing')
options=(!strip !debug)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")

_egui_fonts_ver=0.37.0
source=("$_pkgname-$pkgver-NOTICE.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/NOTICE"
        "$_pkgname-$pkgver-LICENSE-brand.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/docs/brand/LICENSE-brand.txt"
        "$_pkgname-$pkgver-LICENSE-app-icon.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/assets/app-icon/LICENSE.txt"
        "$_pkgname-$pkgver-OFL-Inter.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/assets/fonts/OFL-Inter.txt"
        "epaint_default_fonts-$_egui_fonts_ver.tar.gz::https://static.crates.io/crates/epaint_default_fonts/epaint_default_fonts-$_egui_fonts_ver.crate")
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums=('a73e743f1bcd2cba4f6b416e7cc782d3061d94bcf4aa517143006cfdaa0d8f14'
            'd516dfeae4a19d636c0d16f389d0a8593efd9dd259b8832bb06722a3dc09e0ce'
            '6426c23f529938deddfbaed543e7135e08b514fa6a75b330734331d877c78faf'
            '262481e844521b326f5ecd053e59b98c8b2da78c8ee1bdbb6e8174305e54935a'
            'cfc1cc505827f4c23eedc297975a0fd038268d41293f389dd8ff3b574aefab19')
sha256sums_x86_64=('228e148d98f8efc39ff762b5266d44aea65a302778018f871b617c5ce017f16b')
sha256sums_aarch64=('16a5f003f32078f1d626a979689ddf0346c09ea2f4ee377228dac57d1f6f65d5')

package() {
  cd "$srcdir/$_pkgname-$pkgver-linux-$CARCH"

  install -dm755 "$pkgdir/usr"
  cp -a bin share "$pkgdir/usr/"
  local _license_dir="$pkgdir/usr/share/licenses/$pkgname"
  local _egui_fonts="$srcdir/epaint_default_fonts-$_egui_fonts_ver/fonts"
  install -Dm644 share/doc/"$_pkgname"/LICENSE-* -t "$_license_dir/"
  install -Dm644 "$srcdir/$_pkgname-$pkgver-"*.txt -t "$_license_dir/"
  install -Dm644 share/doc/"$_pkgname"/OFL-*.txt -t "$_license_dir/"
  install -Dm644 "$_egui_fonts/OFL.txt" "$_license_dir/egui-NotoEmoji-OFL.txt"
  install -Dm644 "$_egui_fonts/UFL.txt" "$_license_dir/egui-Ubuntu-UFL.txt"
  install -Dm644 "$_egui_fonts/Hack-Regular.txt" "$_license_dir/egui-Hack.txt"
  install -Dm644 "$_egui_fonts/emoji-icon-font-mit-license.txt" "$_license_dir/egui-emoji-icon-font-MIT.txt"
}
