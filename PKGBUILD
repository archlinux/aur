# Maintainer: Unic <release at uniclipboard dot app>
pkgname=uniclipboard-official-bin
pkgver=2.10.0
pkgrel=1
pkgdesc='Cross-device clipboard synchronization'
arch=('x86_64' 'aarch64')
url='https://uniclipboard.app'
license=('GPL-3.0-only')
depends=('gtk4>=1:4.14' 'gtk4-layer-shell' 'libxext' 'libpulse')
provides=('uniclipboard')
conflicts=('uniclipboard' 'uniclipboard-bin' 'uniclipboard-git')
options=('!strip' '!debug')
_deb_x86_64='uniclipboard-2.10.0-build.1-linux-amd64.deb'
_deb_aarch64='uniclipboard-2.10.0-build.1-linux-arm64.deb'
source_x86_64=('https://github.com/UniClipboard/UniClipboard/releases/download/desktop%2Fv2.10.0-build.1/uniclipboard-2.10.0-build.1-linux-amd64.deb')
sha256sums_x86_64=('9f3c5635b20b6122b68df2ce4fa4cbce54ea37504fbc841817a01a6b5dd3c169')
source_aarch64=('https://github.com/UniClipboard/UniClipboard/releases/download/desktop%2Fv2.10.0-build.1/uniclipboard-2.10.0-build.1-linux-arm64.deb')
sha256sums_aarch64=('98a2f79a6a7b31447a503cf5e4c36950dfd7e1bafa7580337a8556bd0542be96')
noextract=("$_deb_x86_64" "$_deb_aarch64")
package() {
  local deb="$_deb_x86_64"
  [[ $CARCH == aarch64 ]] && deb="$_deb_aarch64"
  cd "$srcdir"
  bsdtar -xf "$deb"
  bsdtar -xf data.tar.* -C "$pkgdir"
}
