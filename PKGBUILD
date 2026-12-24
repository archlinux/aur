# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=shutr-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Fast screenshot tool for Hyprland (prebuilt)'
arch=('x86_64')
url='https://git.arch-box.net/LukasVH/shutr'
license=('GPL-3.0-or-later')
depends=('glibc' 'hyprland' 'libgcc')
provides=("shutr=$pkgver")
conflicts=('shutr')
options=('!strip' '!debug')
_dir="shutr-$pkgver-x86_64-linux"
source=("$url/releases/download/v$pkgver/$_dir.tar.gz")
sha256sums=('a61e908344a3d9aa2cb049bd876a7a954f9d0163849edac77d2c667741d68bf8')

package() {
  cd "$_dir"
  install -Dm755 shutr "$pkgdir/usr/bin/shutr"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
