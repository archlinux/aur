# Maintainer: Rodney Osodo <socials@rodneyosodo.com>

pkgname=absmach-fluxmq
_pkgname=fluxmq
pkgver=1.0.1
pkgrel=1
pkgdesc='High-performance scalable message broker for modern event-driven applications'
arch=(x86_64 aarch64)
url="https://github.com/absmach/$_pkgname"
license=(Apache-2.0)
makedepends=(go)
provides=("$_pkgname")
conflicts=("$_pkgname" "$_pkgname-bin" "$_pkgname-git")
source=("$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3c04c0811292794dd2ab2bdf467b61054518f58f34322079e8f44ede04d38485')

build() {
  cd "$_pkgname-$pkgver"
  export CGO_ENABLED=0
  export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
  go build -ldflags "-s -w -X github.com/absmach/$_pkgname.Version=v$pkgver" -o build/fluxmq ./cmd
}

package() {
  cd "$_pkgname-$pkgver"
  install -Dm755 build/fluxmq "$pkgdir/usr/bin/fluxmq"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 examples/*.yaml -t "$pkgdir/usr/share/$pkgname/examples/"
}
