# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=shutr-bin
pkgver=1.0.1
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
sha256sums=('e8e45e2d9e1669c491cc798964a7ce88f3137f4eb442e83b3c3e21f360661da6')

package() {
  cd "$_dir"
  install -Dm755 shutr "$pkgdir/usr/bin/shutr"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
