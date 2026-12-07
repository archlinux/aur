# Maintainer: Unic <release at uniclipboard dot app>
pkgname=uniclipboard-official-bin
pkgver=2.3.0
pkgrel=10
pkgdesc='Cross-device clipboard synchronization'
arch=('x86_64' 'aarch64')
url='https://uniclipboard.app'
license=('AGPL-3.0-only')
depends=('gtk3' 'libappindicator-gtk3' 'gtk-layer-shell')
provides=('uniclipboard')
conflicts=('uniclipboard' 'uniclipboard-bin' 'uniclipboard-git')
options=('!strip' '!debug')
_deb_x86_64='uniclipboard-2.3.0-build.10-linux-amd64.deb'
_deb_aarch64='uniclipboard-2.3.0-build.10-linux-arm64.deb'
source_x86_64=('https://github.com/UniClipboard/UniClipboard/releases/download/desktop%2Fv2.3.0-build.10/uniclipboard-2.3.0-build.10-linux-amd64.deb')
sha256sums_x86_64=('9d29a76fc269a4dd6fb0249e3a009a62000e853b73192bac6f0b02bf7ec124b5')
source_aarch64=('https://github.com/UniClipboard/UniClipboard/releases/download/desktop%2Fv2.3.0-build.10/uniclipboard-2.3.0-build.10-linux-arm64.deb')
sha256sums_aarch64=('b4fbc96a202ad1bdb69f2ce3d755c27fd5ac5f67f488b9cba281c8da5f15098c')
noextract=("$_deb_x86_64" "$_deb_aarch64")
package() {
  local deb="$_deb_x86_64"
  [[ $CARCH == aarch64 ]] && deb="$_deb_aarch64"
  cd "$srcdir"
  bsdtar -xf "$deb"
  bsdtar -xf data.tar.* -C "$pkgdir"
}
