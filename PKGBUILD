# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=pickr-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Fast color picker for Hyprland (prebuilt)'
arch=('x86_64')
url='https://git.arch-box.net/LukasVH/pickr'
license=('GPL-3.0-or-later')
depends=('glibc' 'hyprland' 'libgcc')
provides=("pickr=$pkgver")
conflicts=('pickr')
options=('!strip' '!debug')
_dir="pickr-$pkgver-x86_64-linux"
source=("$url/releases/download/v$pkgver/$_dir.tar.gz")
sha256sums=('fe0ed37edfdc8da81d9730dc30762a2b3ffff2b54b9f2970425c6ae090ce3b5a')

package() {
  cd "$_dir"
  install -Dm755 pickr "$pkgdir/usr/bin/pickr"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
