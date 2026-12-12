# This file is part of BlackArch Linux ( https://www.blackarch.org/ ).
# See COPYING for license details.

pkgname=sdns
pkgver=1.9.2
pkgrel=1
pkgdesc='Recursive DNS resolver server with DNSSEC support, focused on preserving privacy.'
arch=('x86_64')
# website: https://sdns.dev/
url="https://github.com/semihalev/$pkgname"
license=('MIT')
makedepends=('go')
provides=("$pkgname")
conflicts=("$pkgname-git" "$pkgname-bin")
source=("$url/archive/refs/tags/v$pkgver.tar.gz")
sha512sums=('0d0ffeee3817005fc10dfbe33a62e1505eb31850fea94d690727365dbc575491a13363b7d856dfbacb13249a2a2e4c4652b3c8b6cfe346f1383d331be0721635')

build() {
  cd "$pkgname-$pkgver"

  GOPATH="$srcdir" go mod download
  GOPATH="$srcdir" go build \
    -trimpath \
    -buildmode=pie \
    -mod=readonly \
    -modcacherw \
    -ldflags "-s -w" \
    -o $pkgname .
}

package() {
  cd "$pkgname-$pkgver"

  # binary
  install -Dm 755 $pkgname "$pkgdir/usr/bin/$pkgname"
  # documentation
  install -Dm 644 -t "$pkgdir/usr/share/doc/$pkgname/" {BENCHMARKS,README}.md
  find docs -type f -name '*.md' -exec install -Dm 644 {} "$pkgdir/usr/share/doc/$pkgname/"{} \;
  # license
  install -Dm 644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

