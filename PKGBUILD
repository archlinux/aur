# Maintainer: Unic <release at uniclipboard dot app>
pkgname=uniclipboard-official-bin
pkgver=2.6.0
pkgrel=7
pkgdesc='Cross-device clipboard synchronization'
arch=('x86_64' 'aarch64')
url='https://uniclipboard.app'
license=('AGPL-3.0-only')
depends=('gtk4>=1:4.14' 'gtk4-layer-shell' 'libxext' 'libpulse')
provides=('uniclipboard')
conflicts=('uniclipboard' 'uniclipboard-bin' 'uniclipboard-git')
options=('!strip' '!debug')
_deb_x86_64='uniclipboard-2.6.0-build.7-linux-amd64.deb'
_deb_aarch64='uniclipboard-2.6.0-build.7-linux-arm64.deb'
source_x86_64=('https://github.com/UniClipboard/UniClipboard/releases/download/desktop%2Fv2.6.0-build.7/uniclipboard-2.6.0-build.7-linux-amd64.deb')
sha256sums_x86_64=('18bc377b29ad84e7e477fe205f82b4905de71353a3a0871033973344c0c3690c')
source_aarch64=('https://github.com/UniClipboard/UniClipboard/releases/download/desktop%2Fv2.6.0-build.7/uniclipboard-2.6.0-build.7-linux-arm64.deb')
sha256sums_aarch64=('4591ac79087196c51aa143cf97ef00d0144156d5151df2db5610e6eda1f0b0ae')
noextract=("$_deb_x86_64" "$_deb_aarch64")
package() {
  local deb="$_deb_x86_64"
  [[ $CARCH == aarch64 ]] && deb="$_deb_aarch64"
  cd "$srcdir"
  bsdtar -xf "$deb"
  bsdtar -xf data.tar.* -C "$pkgdir"
}
