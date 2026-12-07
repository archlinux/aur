# Maintainer: BanzaiBrotha
pkgname=flydigi-vader4d
pkgver=0.2.0
pkgrel=2
pkgdesc='Userspace DInput driver for Flydigi Vader 4 Pro (Rust)'
arch=('x86_64')
url='https://github.com/JochemKuipers/flydigi-spacestation-linux'
license=('MIT')
depends=('systemd' 'udev')
makedepends=('cargo' 'rust' 'git' 'python')
install="$pkgname.install"
source=("$pkgname-$pkgver.tar.gz::https://github.com/JochemKuipers/flydigi-spacestation-linux/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d042715c8b2a9bb260f6191208bc9adb3c3d898017762f5f2972a059ef267162')

prepare() {
  ln -sfn "flydigi-spacestation-linux-$pkgver" "$srcdir/$pkgname-$pkgver"
}

build() {
  cd "$srcdir/$pkgname-$pkgver"
  # v0.2.0 ships stage.py; later tags use stage.sh
  if [[ -f packaging/stage.sh ]]; then
    ./packaging/stage.sh driver --force-build --out "$srcdir/stage-driver"
  else
    python packaging/stage.py driver --force-build --out "$srcdir/stage-driver"
  fi
}

package() {
  cp -a "$srcdir/stage-driver/." "$pkgdir/"
}
