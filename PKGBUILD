# Maintainer: Selene Bray-Hernandez <selebray1998 (at) gmail (dot) com>

pkgname=wwiseutil
pkgver=1.1
pkgrel=2
pkgdesc='Tools for unpacking and modifying Wwise SoundBank and File Package files'
arch=('x86_64')
url='https://github.com/Selene0623/wwiseutil'
license=('GPL-3.0-only')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::https://github.com/hpxro7/wwiseutil/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('cb5adc1aaf08b870bfd6b3ecc3652f6c7b70abba2c755de4fd7dc79098f59542')

prepare() {
  cd "$pkgname-$pkgver"
  # Upstream fork has no go.mod; internal imports use github.com/hpxro7/wwiseutil
  go mod init github.com/hpxro7/wwiseutil
  rm -rf gui
}

build() {
  cd "$pkgname-$pkgver"
  go build \
    -buildmode=pie \
    -trimpath \
    -mod=mod \
    -modcacherw \
    -o wwiseutil ./cmd
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 wwiseutil "$pkgdir/usr/bin/wwiseutil"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
