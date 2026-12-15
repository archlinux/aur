# Maintainer: Simon Paul <simonpaul@mailbox.org>

pkgname=twad
pkgver=0.41.0
pkgrel=1
pkgdesc='Manage DOOM engines and mods with the terminal wad launcher'
arch=('x86_64' 'aarch64')
url="https://github.com/zmnpl/twad"
license=('MIT')
makedepends=('go')
conflicts=('twad-git' 'twad-bin')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('764175e6279e5a95451c20b8820f068f9e500850a3a595f64babef249361ceef')

build() {
  cd "$pkgname-$pkgver"
  export CGO_ENABLED=0
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  go build -o $pkgname .
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 $pkgname "$pkgdir/usr/bin/$pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
