# Maintainer: noraj <printf %s 'YWxleGFuZHJlLnphbm5pQGV1cm9wZS5jb20='|base64 -d>

pkgname=sdns
pkgver=1.9.4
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
sha512sums=('79b4ae3a5f8578dc8de263d1bca449a2ebb8cf4ca9608c4f1e1db819ec225cb7ca7a611cdb7f71f96243b8fae297d4e41aac09c5ad912673a08dffbacc287dfd')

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

