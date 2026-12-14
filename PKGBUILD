# Maintainer: Aaron Kaiser <a_kaiser+arch at posteo dot de>

pkgname=age-keylookup
pkgver=0.11.0
pkgrel=1
pkgdesc='A tool to look up age public keys from a keyserver'
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/FiloSottile/torchwood"
license=('BSD-3-Clause')
depends=('glibc')
makedepends=('go')
source=("$url/archive/refs/tags/v$pkgver.tar.gz")
sha512sums=('488af5b7b78ab0f2771520e2089a76a35033e5ed9a9306abefd5ca477178ab1b9d0e61557ccb95d8213158d8bc158a8f8be575dd74b1a2441738e0c5408445e6')

build() {
  cd "torchwood-$pkgver"
  go build \
    -trimpath \
    -buildmode=pie \
    -mod=readonly \
    -modcacherw \
    -ldflags "-X main.Version=$pkgver -linkmode external -extldflags \"$LDFLAGS\"" \
    -o . ./cmd/age-keylookup
}

package() {
  cd "torchwood-$pkgver"
  install -Dm755 -t "$pkgdir/usr/bin/" "$pkgname"

  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE
}
