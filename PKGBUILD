pkgname=datacraft-bin
pkgver=0.20.0
pkgrel=1
pkgdesc='Lightweight desktop client for SQL databases (precompiled release)'
arch=('x86_64' 'aarch64')
url='https://github.com/javy-fernandez/datacraft'
license=('MIT' 'Apache-2.0')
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
conflicts=('datacraft-git')
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::https://github.com/javy-fernandez/datacraft/releases/download/v$pkgver/DataCraft-$pkgver-linux-x64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::https://github.com/javy-fernandez/datacraft/releases/download/v$pkgver/DataCraft-$pkgver-linux-arm64.tar.gz")
sha256sums_x86_64=('24ccebfb67e8cadf611443edb9464a72f58cdaea3cdd385410169a2a283bb994')
sha256sums_aarch64=('27dfdebc7b0949d5505c435594fb3ed49a5fbf0e7f4ea8acb38b7b0ff31576f5')

package() {
  install -Dm755 "$srcdir/DataCraft/datacraft" "$pkgdir/usr/bin/datacraft"
  install -Dm644 "$srcdir/DataCraft/datacraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/datacraft.png"
  install -Dm644 "$srcdir/DataCraft/datacraft.desktop" "$pkgdir/usr/share/applications/datacraft.desktop"
  install -Dm644 "$srcdir/DataCraft/LICENSE-MIT" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 "$srcdir/DataCraft/LICENSE-APACHE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}
