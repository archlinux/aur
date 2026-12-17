# Maintainer: Sebastian Korotkiewicz <skorotkiewicz@gmail.com>
pkgname=photocraft-bin
_pkgname=${pkgname%-bin}
pkgver=0.24.6
pkgrel=2
pkgdesc='Layer-based image and photo editor (prebuilt binaries)'
arch=('x86_64' 'aarch64')
url="https://github.com/storytold/$_pkgname"
license=('MIT' 'Apache-2.0' 'OFL-1.1' 'LicenseRef-ArtCraft-brand'
         'BSD-3-Clause' 'Unicode-3.0' 'Zlib' 'Ubuntu-font-1.0' 'Bitstream-Vera'
         'ISC' 'IJG' 'CC0-1.0' 'LicenseRef-SCOWL')
depends=('glibc' 'libgcc' 'hicolor-icon-theme' 'libxkbcommon' 'libxkbcommon-x11'
         'libx11' 'libxcursor' 'libxi' 'wayland'
         'libglvnd' 'vulkan-icd-loader' 'dbus' 'fontconfig')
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
        "$_pkgname-$pkgver-LICENSE-SCOWL.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/assets/dict/LICENSE-SCOWL.txt"
        "$_pkgname-$pkgver-OFL-Inter.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/assets/fonts/OFL-Inter.txt"
        "$_pkgname-$pkgver-OFL-JetBrainsMono.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/assets/fonts/OFL-JetBrainsMono.txt"
        "$_pkgname-$pkgver-LICENSE-lucide.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/assets/icons/LICENSE-lucide.txt"
        "epaint_default_fonts-$_egui_fonts_ver.tar.gz::https://static.crates.io/crates/epaint_default_fonts/epaint_default_fonts-$_egui_fonts_ver.crate")
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums=('1c7f55355e7d821f9ae1071639d6d58f57480d65128715d409f0da79acff6d64'
            'f0a582a0645a2ec9c979ac2619e9503315483a33f1bb39b56fe5b55632b0ca79'
            'a5cf25f3f3c2fe2c6d294db04f1bfea7259ac21e8edde5c7fabaa4c379e94795'
            'e2a852424fe4ee684225a6a8a34c73f8944f11ad825b7fc3a58ddcee617ed23d'
            '262481e844521b326f5ecd053e59b98c8b2da78c8ee1bdbb6e8174305e54935a'
            'a76abf002c49097d146e86740a3105a5d00450b1592e820a1109a8c5680cd697'
            'b495047bd93a9b06913511076f504daba17d5bbeb3e0650f3bb53a4220329c57'
            'cfc1cc505827f4c23eedc297975a0fd038268d41293f389dd8ff3b574aefab19')
sha256sums_x86_64=('b4fe2594df1481a3c24348ecfaab2611e8594f757373b70975f5802635a27859')
sha256sums_aarch64=('329099cdee20a8bb7938d80e80cf1d19c0b70be1ba359d653aaeb598bad44e7f')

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
