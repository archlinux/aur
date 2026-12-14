# Maintainer: bromigOS <packages@bromigos.org>
# Contributor: blackflame
pkgname=mehshell
pkgver=0.2.8
pkgrel=1
pkgdesc='Fast parallel zsh prompt engine for bromigOS'
arch=('x86_64' 'aarch64')
url='https://github.com/bromigos-org/mehshell'
license=('MIT' 'Unicode-3.0')
depends=('zsh')
makedepends=('go')
conflicts=('mehshell-bin')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d484752c180c95da12666160fa5d43a7e00a00a473ed88b72d84e0265ab75ab2')
build() {
  cd "$pkgname-$pkgver"
  CGO_ENABLED=0 go build -trimpath -ldflags="-s -w -X main.Version=$pkgver" -o mehshell .
}
check() {
  cd "$pkgname-$pkgver"
  go vet ./...
  go test ./...
}
package() {
  cd "$pkgname-$pkgver"
  install -Dm755 mehshell "$pkgdir/usr/bin/mehshell"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 LICENSE-UNICODE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-UNICODE"
}
