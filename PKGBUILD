# Maintainer: Freed-Wu <wuzhenyu@ustc.edu>

pkgname=make-ls
pkgver=0.1.27
pkgrel=1
pkgdesc='Language server for Makefiles'
arch=('x86_64' 'aarch64')
url='https://github.com/owenrumney/make-ls'
license=('MIT')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::https://github.com/owenrumney/make-ls/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d26b33a7868ccbbdcf0feb5d69d960643285582b31920d5fcf7cbb11be853d31')

build() {
    cd "$pkgname-$pkgver"
    go build -trimpath -ldflags '-s -w' -o make-ls ./cmd/make-ls
}

check() {
    cd "$pkgname-$pkgver"
    go test ./...
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 make-ls "$pkgdir/usr/bin/make-ls"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
