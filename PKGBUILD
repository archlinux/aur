# Maintainer: Thomas Wearmouth <tomwmth@pm.me>

pkgname='pelican-wings'
pkgver='1.0.0'
pkgrel=1
pkgdesc="Pelican's server control daemon"
arch=('x86_64' 'aarch64')
url='https://github.com/pelican/wings'
license=('MIT')
depends=('docker')
makedepends=('go')
conflicts=('pterodactyl-wings' 'pterodactyl-wings-bin')
source=(
  "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
  "$pkgname.service"
)
sha256sums=(
  '4d47ba6f870a9e2b8a0f9fc777dedf77b718238c325875ea3d2095448bc5ad93'
  'f1755e5ae48f8275ff3ff50bcae363f22a4010fa408d69f43625e3cc261a894b'
)

prepare() {
  cd "wings-$pkgver"
  mkdir -p build/
}

build() {
  cd "wings-$pkgver"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOPATH="${srcdir}"
  export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
  go build -o build -ldflags "-linkmode=external -X github.com/pelican/wings/system.Version=$pkgver" ./wings.go
}

package() {
  cd "wings-$pkgver"
  install -d "$pkgdir/etc/pelican"
  install -D -m 755 build/wings "$pkgdir/usr/bin/wings"
  install -D -m 644 "$srcdir/$pkgname.service" "$pkgdir/usr/lib/systemd/system/$pkgname.service"
  install -D -m 644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
