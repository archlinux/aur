# Maintainer: BanzaiBrotha
pkgname=flydigi-vader4d
pkgver=0.2.2
pkgrel=1
pkgdesc='Userspace DInput driver for Flydigi Vader 4 Pro (Rust)'
arch=('x86_64')
url='https://github.com/JochemKuipers/flydigi-spacestation-linux'
license=('MIT')
depends=('systemd' 'udev')
makedepends=('cargo' 'rust' 'git')
# ring's C/asm objects break under makepkg's CFLAGS -flto=auto + rust-lld.
options=('!lto')
install="$pkgname.install"
source=("$pkgname-$pkgver.tar.gz::https://github.com/JochemKuipers/flydigi-spacestation-linux/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e84f0d23a1a4552920e87cc739934130e6c904796adfa094e05c75f84cd329ea')

prepare() {
  ln -sfn "flydigi-spacestation-linux-$pkgver" "$srcdir/$pkgname-$pkgver"
}

build() {
  cd "$srcdir/$pkgname-$pkgver"
  ./packaging/stage.sh driver --force-build --out "$srcdir/stage-driver"
}

package() {
  cp -a "$srcdir/stage-driver/." "$pkgdir/"
}
