# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=markr-bin
pkgver=1.0.0
pkgrel=1
pkgdesc='Fast screenshot annotation tool for Wayland (prebuilt)'
arch=('x86_64')
url='https://git.arch-box.net/LukasVH/markr'
license=('GPL-3.0-or-later')
# Most of these are loaded at runtime, so ldd and namcap do not see them.
depends=('fontconfig' 'glibc' 'libgcc' 'libglvnd' 'libx11' 'libxcursor' 'libxi'
         'libxkbcommon' 'libxkbcommon-x11' 'ttf-font' 'wayland')
optdepends=('zenity: choose files'
            'kdialog: choose files, instead of zenity')
provides=("markr=$pkgver")
conflicts=('markr')
options=('!strip' '!debug')
_dir="markr-$pkgver-x86_64-linux"
source=("$url/releases/download/v$pkgver/$_dir.tar.gz")
sha256sums=('85205661aeea1b2a2289d6fc9e3458e0519ff78aebdba0fbb0e596d5cfbf2f85')

package() {
  cd "$_dir"
  install -Dm755 markr "$pkgdir/usr/bin/markr"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
