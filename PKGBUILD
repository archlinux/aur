# Maintainer: toxdes <hi@toxdes.com>
pkgname=vylk-git
pkgver=3.1.8
pkgrel=1
pkgdesc="Lightweight, low-resource single-binary markdown notes editor"
arch=('x86_64' 'aarch64')
url="https://github.com/toxdes/vylk"
license=('MIT')
provides=("vylk=${pkgver}")
conflicts=('vylk')
depends=()
makedepends=('git' 'go' 'bun' 'python')
source=('git+https://github.com/toxdes/vylk.git')
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/vylk"
  git describe --long --tags --always | sed 's/^v//;s/-/./g'
}

build() {
  cd "$srcdir/vylk"
  # build.py embeds minified, precompressed web assets (Bun is build-time only).
  local goarch=amd64
  [[ "$CARCH" == aarch64 ]] && goarch=arm64
  VERSION="${pkgver}" python build.py --target-os linux --target-arch "$goarch" --output vylk --upx never
}

package() {
  cd "$srcdir/vylk"
  install -Dm755 vylk "$pkgdir/usr/bin/vylk"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/acknowledgements" acknowledgements/*.txt
}
