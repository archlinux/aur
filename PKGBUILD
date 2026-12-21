# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=tock
pkgver=2.5.0
pkgrel=1
pkgdesc='Powerful time tracking tool for the command line with an interactive TUI'
arch=('x86_64' 'aarch64')
url='https://github.com/kriuchkov/tock'
license=('GPL-3.0-only')
depends=('glibc')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('d2c740a44f35f8d99b58252bdf79a164c548beb649c1b61f5319115d29fd2f15e7d639090eef2ac04a86519ed294985acd4594686051e0152c1ed0796880019f')

prepare() {
    cd "$pkgname-$pkgver"
    mkdir -p build
    export GOPATH="$srcdir/gopath"
    export GOFLAGS="-modcacherw"
    go mod download
}

build() {
    cd "$pkgname-$pkgver"
    export GOPATH="$srcdir/gopath"
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
    go build -o build/tock \
        -ldflags "-linkmode=external -X github.com/kriuchkov/tock/internal/app/commands.version=${pkgver}" \
        ./cmd/tock

    ./build/tock completion bash > build/tock.bash
    ./build/tock completion fish > build/tock.fish
    ./build/tock completion zsh > build/_tock
}

check() {
    cd "$pkgname-$pkgver"
    export GOPATH="$srcdir/gopath"
    go test ./...
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 build/tock -t "$pkgdir/usr/bin"
    install -Dm644 build/tock.bash "$pkgdir/usr/share/bash-completion/completions/tock"
    install -Dm644 build/tock.fish "$pkgdir/usr/share/fish/vendor_completions.d/tock.fish"
    install -Dm644 build/_tock "$pkgdir/usr/share/zsh/site-functions/_tock"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 README.md tock.yaml.example docs/*.md -t "$pkgdir/usr/share/doc/$pkgname"
}
