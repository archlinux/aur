# Maintainer: lcd1232 <aur.jbn0js@lcd1232.com>

pkgname=sekhmetx-bin
_pkgname=sekhmetx
pkgver=0.9.12
pkgrel=1
pkgdesc='Fast native DICOM viewer (2D, MPR, 3D, study comparison), a Rust port of IsiX/Horos'
arch=('x86_64')
url='https://github.com/CosmicTaco22/SekhmetX'
license=('LGPL-3.0-only')
depends=(
  'dbus'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
)
optdepends=(
  'xdg-desktop-portal: native file dialogs'
  'zenity: fallback file dialogs'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("$_pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$_pkgname-v$pkgver-linux-x86_64.tar.gz")
sha256sums=('98f9c0271f94fb957b4d5611f93a1fb2ec6ee4caff8c2cf8856bc6f2dedae4b2')

package() {
  cd "$_pkgname"
  install -Dm755 sekhmetx "$pkgdir/usr/bin/sekhmetx"
  install -Dm644 sekhmetx.desktop "$pkgdir/usr/share/applications/sekhmetx.desktop"
  install -Dm644 sekhmetx.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/sekhmetx.png"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE COPYING NOTICE
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CHANGELOG.md
}
