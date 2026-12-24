# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=shutr-bin
pkgver=1.0.0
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
sha256sums=('3ef5bccfb5f9a371a7cd33eeda432eb112801479fc0d392fa10a0d9cda9e9753')

package() {
  cd "$_dir"
  install -Dm755 shutr "$pkgdir/usr/bin/shutr"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
