pkgname=datacraft-bin
pkgver=0.22.3
pkgrel=1
pkgdesc='Lightweight desktop client for SQL databases (precompiled release)'
arch=('x86_64' 'aarch64')
url='https://github.com/javy-fernandez/datacraft'
license=('MIT' 'Apache-2.0' 'OFL-1.1' 'Ubuntu-font-1.0' 'Bitstream-Vera')
options=('!strip' '!debug')
depends=('dbus' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libx11' 'libxcursor'
         'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'sqlite'
         'vulkan-driver' 'vulkan-icd-loader' 'wayland')
optdepends=(
  'gnome-keyring: store database passwords in the Secret Service'
  'kwallet: store database passwords in the Secret Service'
  'oracle-instantclient-basic: Oracle connections (libclntsh)'
  'xdg-desktop-portal: native open and save dialogs'
  'zenity: open and save dialogs when no portal is available'
  'xdg-utils: open links with xdg-open'
)
provides=('datacraft')
conflicts=('datacraft')
source=(
  "epaint_default_fonts-0.36.2.tar.gz::https://static.crates.io/crates/epaint_default_fonts/epaint_default_fonts-0.36.2.crate"
  "Inter-LICENSE.txt::https://raw.githubusercontent.com/rsms/inter/v3.19/LICENSE.txt"
  "JetBrainsMono-OFL.txt::https://raw.githubusercontent.com/JetBrains/JetBrainsMono/v2.304/OFL.txt"
)
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::https://github.com/javy-fernandez/datacraft/releases/download/v$pkgver/DataCraft-$pkgver-linux-x64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::https://github.com/javy-fernandez/datacraft/releases/download/v$pkgver/DataCraft-$pkgver-linux-arm64.tar.gz")
sha256sums=('773fa9c96dd0dbef887e39d0ed6177f141cce4d68e6041df77570aa3702dfa13'
            '4d7d9c95e7d7f2f0ebf76d5e0b344826b74e903a34028ee18ab54bb639e45906'
            '30f0c136e3c88e422d0791acd97238870f9054a9729bc34cf2ff0d4ed8cac4ad')
sha256sums_x86_64=('eaa9331a4f816c451d83efb767d0d813175da286dd0e37b3cfc3cb02b69ac9ad')
sha256sums_aarch64=('73fe11204a3e223281d5f84cf27dd1602b43c756f6888240a58e977948001363')

package() {
  install -Dm755 "$srcdir/DataCraft/datacraft" "$pkgdir/usr/bin/datacraft"
  install -Dm644 "$srcdir/DataCraft/datacraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/datacraft.png"
  install -Dm644 "$srcdir/DataCraft/datacraft.desktop" "$pkgdir/usr/share/applications/datacraft.desktop"
  install -Dm644 "$srcdir/DataCraft/LICENSE-MIT" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 "$srcdir/DataCraft/LICENSE-APACHE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"

  local _f="$srcdir/epaint_default_fonts-0.36.2/fonts" _l="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 "$_f/OFL.txt" "$_l/egui-NotoEmoji-OFL.txt"
  install -Dm644 "$_f/UFL.txt" "$_l/egui-Ubuntu-UFL.txt"
  install -Dm644 "$_f/Hack-Regular.txt" "$_l/egui-Hack.txt"
  install -Dm644 "$_f/emoji-icon-font-mit-license.txt" "$_l/egui-emoji-icon-font-MIT.txt"
  install -Dm644 "$srcdir/Inter-LICENSE.txt" "$_l/Inter-OFL.txt"
  install -Dm644 "$srcdir/JetBrainsMono-OFL.txt" "$_l/JetBrainsMono-OFL.txt"
}
