# Maintainer: Rodney Osodo <socials@rodneyosodo.com>

pkgname=absmach-mproxy
_pkgname=mproxy
pkgver=0.5.0
pkgrel=1
pkgdesc='Policy-enforcement multi-protocol proxy'
arch=(x86_64 aarch64)
url="https://github.com/absmach/$_pkgname"
license=(Apache-2.0)
makedepends=(go)
provides=(mproxy mgate)
conflicts=(mproxy mproxy-bin mproxy-git mgate mgate-bin mgate-git)
source=("$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('555810a88b684ca1b55cbeafcee1106c531a1ed5dd8188a92a60381cb19b64da')

build() {
  cd "$_pkgname-$pkgver"
  export CGO_ENABLED=0
  export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
  go build -ldflags '-s -w' -o build/mgate ./cmd
}

package() {
  cd "$_pkgname-$pkgver"
  install -Dm755 build/mgate "$pkgdir/usr/bin/mgate"
  ln -s mgate "$pkgdir/usr/bin/mproxy"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 .env "$pkgdir/usr/share/$pkgname/mproxy.env.example"
}
