# Maintainer: Unic <release at uniclipboard dot app>
pkgname=uniclipboard-official-bin
pkgver=2.9.0
pkgrel=8
pkgdesc='Cross-device clipboard synchronization'
arch=('x86_64' 'aarch64')
url='https://uniclipboard.app'
license=('GPL-3.0-only')
depends=('gtk4>=1:4.14' 'gtk4-layer-shell' 'libxext' 'libpulse')
provides=('uniclipboard')
conflicts=('uniclipboard' 'uniclipboard-bin' 'uniclipboard-git')
options=('!strip' '!debug')
_deb_x86_64='uniclipboard-2.9.0-build.8-linux-amd64.deb'
_deb_aarch64='uniclipboard-2.9.0-build.8-linux-arm64.deb'
source_x86_64=('https://github.com/UniClipboard/UniClipboard/releases/download/desktop%2Fv2.9.0-build.8/uniclipboard-2.9.0-build.8-linux-amd64.deb')
sha256sums_x86_64=('a9c95fdafbd13d3f1eac3b067b9bbf4bb35b4c4a3b42ad7d3da55cc736896a79')
source_aarch64=('https://github.com/UniClipboard/UniClipboard/releases/download/desktop%2Fv2.9.0-build.8/uniclipboard-2.9.0-build.8-linux-arm64.deb')
sha256sums_aarch64=('a913c0044a3d0638bc4732b099f67f921dc0def3b138db93cc91a4ed6988ea9d')
noextract=("$_deb_x86_64" "$_deb_aarch64")
package() {
  local deb="$_deb_x86_64"
  [[ $CARCH == aarch64 ]] && deb="$_deb_aarch64"
  cd "$srcdir"
  bsdtar -xf "$deb"
  bsdtar -xf data.tar.* -C "$pkgdir"
}
