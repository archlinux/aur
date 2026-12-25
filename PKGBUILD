# Maintainer: Adrian Petrescu <adrian@apetre.sc>

pkgname=mainichigo
pkgver=1.1.0
pkgrel=1
pkgdesc='A wallpaper that plays out one game of Go a day, stone by stone'
arch=('x86_64' 'aarch64')
url='https://github.com/apetresc/mainichigo'
license=('GPL-3.0-only AND BSD-3-Clause') # the classic style is a port of BSD code
depends=('glibc')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'mainichigo.service')
sha256sums=('9ee5ef5e1825111b2011249b460320aea3667eac1ef4beeb72ca7b350c9bc9b2'
            'b1d4584e2e29bddbfcfd49b7eaa8b547d2d87a6e33d117eff43cc1141312f3dd')

prepare() {
  cd "$pkgname-$pkgver"

  export GOPATH="$srcdir"/gopath
  go mod download -modcacherw
}

build() {
  cd "$pkgname-$pkgver"

  export GOPATH="$srcdir"/gopath
  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'

  go build -ldflags "-linkmode=external -X main.version=v$pkgver" ./cmd/mainichigo
}

check() {
  cd "$pkgname-$pkgver"

  export GOPATH="$srcdir"/gopath
  # One test has systemd-analyze check the service file, which wants this directory to exist
  XDG_RUNTIME_DIR="$srcdir" go test -modcacherw ./...
}

package() {
  # The same service that "mainichigo install" writes into the home directory, so that
  # "systemctl --user enable --now mainichigo" is all it takes
  install -Dm644 mainichigo.service -t "$pkgdir"/usr/lib/systemd/user

  cd "$pkgname-$pkgver"
  install -Dm755 mainichigo -t "$pkgdir"/usr/bin
  install -Dm644 NOTICE -t "$pkgdir"/usr/share/licenses/$pkgname
  install -Dm644 README.md -t "$pkgdir"/usr/share/doc/$pkgname
}
