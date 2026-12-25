# Maintainer: Unic <release at uniclipboard dot app>
pkgname=uniclipboard-official-bin
pkgver=2.8.0
pkgrel=5
pkgdesc='Cross-device clipboard synchronization'
arch=('x86_64' 'aarch64')
url='https://uniclipboard.app'
license=('GPL-3.0-only')
depends=('gtk4>=1:4.14' 'gtk4-layer-shell' 'libxext' 'libpulse')
provides=('uniclipboard')
conflicts=('uniclipboard' 'uniclipboard-bin' 'uniclipboard-git')
options=('!strip' '!debug')
_deb_x86_64='uniclipboard-2.8.0-build.5-linux-amd64.deb'
_deb_aarch64='uniclipboard-2.8.0-build.5-linux-arm64.deb'
source_x86_64=('https://github.com/UniClipboard/UniClipboard/releases/download/desktop%2Fv2.8.0-build.5/uniclipboard-2.8.0-build.5-linux-amd64.deb')
sha256sums_x86_64=('8a0fe13b9d7fb8ccdc32f3d5baf8b6982a3374fd971f1f66d228429e30455fbe')
source_aarch64=('https://github.com/UniClipboard/UniClipboard/releases/download/desktop%2Fv2.8.0-build.5/uniclipboard-2.8.0-build.5-linux-arm64.deb')
sha256sums_aarch64=('d5cd7c71e39c67713eed9843481a01d31a2426b47740e1bcaaef5e1291083215')
noextract=("$_deb_x86_64" "$_deb_aarch64")
package() {
  local deb="$_deb_x86_64"
  [[ $CARCH == aarch64 ]] && deb="$_deb_aarch64"
  cd "$srcdir"
  bsdtar -xf "$deb"
  bsdtar -xf data.tar.* -C "$pkgdir"
}
