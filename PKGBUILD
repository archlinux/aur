# Maintainer: BanzaiBrotha
pkgname=flydigi-spacestation
pkgver=0.2.2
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
  'qt6-base'
  'qt6-declarative'
)
provides=('vader-companion')
replaces=('vader-companion')
# ring's C/asm objects break under makepkg's CFLAGS -flto=auto + rust-lld.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::https://github.com/JochemKuipers/flydigi-spacestation-linux/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e84f0d23a1a4552920e87cc739934130e6c904796adfa094e05c75f84cd329ea')

prepare() {
  ln -sfn "flydigi-spacestation-linux-$pkgver" "$srcdir/$pkgname-$pkgver"
}

build() {
  cd "$srcdir/$pkgname-$pkgver"
  export QMAKE="${QMAKE:-qmake6}"
  ./packaging/stage.sh companion --force-build --out "$srcdir/stage-companion"
}

package() {
  cp -a "$srcdir/stage-companion/." "$pkgdir/"
}
