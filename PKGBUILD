# Maintainer: Sebastian Korotkiewicz <skorotkiewicz@gmail.com>
pkgname=vectorcraft-bin
_pkgname=${pkgname%-bin}
pkgver=0.26.0
pkgrel=2
pkgdesc='Vector illustration and graphics editor (prebuilt binaries)'
arch=('x86_64' 'aarch64')
url="https://github.com/storytold/$_pkgname"
license=('MIT' 'Apache-2.0' 'OFL-1.1' 'LicenseRef-ArtCraft-brand'
         'BSD-3-Clause' 'Unicode-3.0' 'Zlib' 'Ubuntu-font-1.0' 'Bitstream-Vera'
         'ISC' 'IJG' 'CC0-1.0')
depends=('glibc' 'libgcc' 'hicolor-icon-theme' 'libxkbcommon' 'libxkbcommon-x11'
         'libx11' 'libxcursor' 'libxi' 'wayland'
         'libglvnd' 'vulkan-icd-loader' 'dbus' 'fontconfig')
optdepends=('vulkan-driver: hardware-accelerated Vulkan rendering'
            'xdg-desktop-portal: native file dialogs'
            'xdg-utils: open external links'
            'zenity: file dialogs when no desktop portal is available'
            'cups: printing'
            'org.freedesktop.secrets: remember passwords between sessions')
options=(!strip !debug)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")

_egui_fonts_ver=0.37.0
source=("$_pkgname-$pkgver-NOTICE.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/NOTICE"
        "$_pkgname-$pkgver-LICENSE-brand.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/docs/brand/LICENSE-brand.txt"
        "$_pkgname-$pkgver-LICENSE-app-icon.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/assets/app-icon/LICENSE.txt"
        "$_pkgname-$pkgver-OFL-Inter.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/assets/fonts/OFL-Inter.txt"
        "$_pkgname-$pkgver-OFL-JetBrainsMono.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/assets/fonts/OFL-JetBrainsMono.txt"
        "$_pkgname-$pkgver-OFL-SourceSans3.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/assets/fonts/OFL-SourceSans3.txt"
        "$_pkgname-$pkgver-OFL-SourceSerif4.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/assets/fonts/OFL-SourceSerif4.txt"
        "$_pkgname-$pkgver-LICENSE-lucide.txt::https://raw.githubusercontent.com/storytold/$_pkgname/v$pkgver/assets/icons/LICENSE-lucide.txt"
        "epaint_default_fonts-$_egui_fonts_ver.tar.gz::https://static.crates.io/crates/epaint_default_fonts/epaint_default_fonts-$_egui_fonts_ver.crate")
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums=('be12e908001d0ac553de763615f3807507b95d67b1434597510c3e44b8b1cc20'
            '197b20a10ffd9474e63c08893440abb7724a410c975829d809390f2ce21fac1e'
            '7323e2ad58efcf69f0871f419531f707ae6bee61d00c7d84de6f8300d7ad19f7'
            '262481e844521b326f5ecd053e59b98c8b2da78c8ee1bdbb6e8174305e54935a'
            'a76abf002c49097d146e86740a3105a5d00450b1592e820a1109a8c5680cd697'
            '56af9b9c6715597e458284a474dc118a50a4150e9d547c70f7b4a33c3e6a9328'
            'c21d7293d87b6d7ab1d0229a2f55b77f33a7613a6a4e66f6693d68d7d8d09464'
            'b495047bd93a9b06913511076f504daba17d5bbeb3e0650f3bb53a4220329c57'
            'cfc1cc505827f4c23eedc297975a0fd038268d41293f389dd8ff3b574aefab19')
sha256sums_x86_64=('46af105429dbf799e1150123ed19e40c546ecfe2a77a9b790a29b7438ce48691')
sha256sums_aarch64=('1fe0ce226ff060a694762975246077a7e8f7aa31dd84241a8fd81adcc60417bc')

package() {
  cd "$srcdir/$_pkgname-$pkgver-linux-$CARCH"

  install -dm755 "$pkgdir/usr"
  cp -a bin share "$pkgdir/usr/"
  local _license_dir="$pkgdir/usr/share/licenses/$pkgname"
  local _egui_fonts="$srcdir/epaint_default_fonts-$_egui_fonts_ver/fonts"
  install -Dm644 share/doc/"$_pkgname"/LICENSE-* -t "$_license_dir/"
  install -Dm644 "$srcdir/$_pkgname-$pkgver-"*.txt -t "$_license_dir/"
  install -Dm644 share/doc/"$_pkgname"/OFL-*.txt -t "$_license_dir/"
  cp -a share/doc/"$_pkgname"/licenses "$_license_dir/"
  install -Dm644 "$_egui_fonts/OFL.txt" "$_license_dir/egui-NotoEmoji-OFL.txt"
  install -Dm644 "$_egui_fonts/UFL.txt" "$_license_dir/egui-Ubuntu-UFL.txt"
  install -Dm644 "$_egui_fonts/Hack-Regular.txt" "$_license_dir/egui-Hack.txt"
  install -Dm644 "$_egui_fonts/emoji-icon-font-mit-license.txt" "$_license_dir/egui-emoji-icon-font-MIT.txt"
}
