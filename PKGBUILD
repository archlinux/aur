# Maintainer: Sebastian Korotkiewicz <skorotkiewicz@gmail.com>
pkgname=photocraft-bin
_pkgname=${pkgname%-bin}
pkgver=0.25.0
pkgrel=1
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
sha256sums=('3aaf574034a89a144f1bf3e3808bb04bff646e80d945e89a798539d242e74ccb'
            'f0a582a0645a2ec9c979ac2619e9503315483a33f1bb39b56fe5b55632b0ca79'
            'a5cf25f3f3c2fe2c6d294db04f1bfea7259ac21e8edde5c7fabaa4c379e94795'
            'e2a852424fe4ee684225a6a8a34c73f8944f11ad825b7fc3a58ddcee617ed23d'
            '262481e844521b326f5ecd053e59b98c8b2da78c8ee1bdbb6e8174305e54935a'
            'a76abf002c49097d146e86740a3105a5d00450b1592e820a1109a8c5680cd697'
            'b495047bd93a9b06913511076f504daba17d5bbeb3e0650f3bb53a4220329c57'
            'cfc1cc505827f4c23eedc297975a0fd038268d41293f389dd8ff3b574aefab19')
sha256sums_x86_64=('3fa2fd2bd61b9ed7703b2a7fabf7fe374d3dbf2318388fcf30605d076392038c')
sha256sums_aarch64=('0753be65ebcd8dff09de01ce4498232b17230e88925f7094bcd16e9f1fb0d79e')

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
