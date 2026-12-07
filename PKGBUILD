# Maintainer: BanzaiBrotha
pkgname=flydigi-spacestation
pkgver=0.2.0
pkgrel=1
pkgdesc='Flydigi Space Station for Linux — configure Vader 4 Pro'
arch=('x86_64')
url='https://github.com/JochemKuipers/flydigi-spacestation-linux'
license=('MIT')
depends=(
  'flydigi-vader4d'
  'fontconfig'
  'libxkbcommon'
  'libxcb'
  'mesa'
)
makedepends=(
  'cargo'
  'rust'
  'git'
  'pkgconf'
  'qt5-base'
  'qt5-declarative'
)
provides=('vader-companion')
replaces=('vader-companion')
source=("$pkgname-$pkgver.tar.gz::https://github.com/JochemKuipers/flydigi-spacestation-linux/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d042715c8b2a9bb260f6191208bc9adb3c3d898017762f5f2972a059ef267162')

prepare() {
  ln -sfn "flydigi-spacestation-linux-$pkgver" "$srcdir/$pkgname-$pkgver"
}

build() {
  cd "$srcdir/$pkgname-$pkgver"
  ./packaging/stage.sh companion --force-build --out "$srcdir/stage-companion"
}

package() {
  cp -a "$srcdir/stage-companion/." "$pkgdir/"
}
