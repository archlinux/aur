# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=pickr-bin
pkgver=0.3.0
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
sha256sums=('cba6c60eb51e0021137e6ebb88e04fe962e79bf29ff0a98a5865eac5bb690cdb')

package() {
  cd "$_dir"
  install -Dm755 pickr "$pkgdir/usr/bin/pickr"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
