# Maintainer: imjiaoyuan <imjiaoyuan@gmail.com>

pkgname=ctty
_tag=v1.4.4-signpath.1
pkgver=1.4.4_signpath.1
pkgrel=1
pkgdesc="Lightweight all-in-one TUI connection manager for SSH, serial, SFTP, telnet and FTP"
arch=('x86_64')
url="https://github.com/zsuroy/ctty"
license=('MIT')
makedepends=('go')
conflicts=('ctty-bin')
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/${_tag}.tar.gz")
sha256sums=('c3afa1b6bacda222bb52061adf2d112b68ca92cf20dfba140a1467dff80f94f3')

build() {
    cd "$srcdir/ctty-${_tag#v}"
    export CGO_ENABLED=0
    export GOPATH="$srcdir/gopath"
    export GOCACHE="$srcdir/gocache"
    export GOFLAGS="-mod=readonly -buildvcs=false"
    export GOPROXY="https://proxy.golang.org"
    go build -trimpath \
        -ldflags "-s -w -X github.com/zsuroy/ctty/cmd.AppVersion=${_tag#v}" \
        -o "$srcdir/$pkgname" .
}

package() {
    install -Dm755 "$srcdir/$pkgname" "$pkgdir/usr/bin/$pkgname"
    install -Dm644 "$srcdir/ctty-${_tag#v}/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
