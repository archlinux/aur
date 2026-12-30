# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=gadak
pkgver=0.26.0
pkgrel=1
pkgdesc='Local SQLite mirror of Jira and Confluence with web UI, CLI and MCP server'
arch=('x86_64' 'aarch64')
url='https://github.com/midagedev/gadak'
license=('Apache-2.0')
depends=('glibc')
optdepends=('gadak-desktop: native desktop window')
makedepends=('go' 'nodejs' 'npm')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('4adda22e239fa933c14eb81227f3b49f2ee8680b2428ed0c522256f5bb9b73e4a4ff3704130ef0b4969ad8a633f2d74a140b4a0d8e2d1e1820dcafb3adda8cf2')

prepare() {
    cd "$pkgname-$pkgver"
    export npm_config_cache="$srcdir/npm-cache"
    npm ci --no-audit --no-fund
    npm ci --no-audit --no-fund --prefix mobile
    go mod download -modcacherw
}

build() {
    cd "$pkgname-$pkgver"

    # Both bundles are embedded in the binary: the web UI and the phone UI at /m/
    npm run build
    make phone

    export CGO_ENABLED=1
    export CGO_CPPFLAGS="$CPPFLAGS"
    export CGO_CFLAGS="$CFLAGS"
    export CGO_CXXFLAGS="$CXXFLAGS"
    export CGO_LDFLAGS="$LDFLAGS"
    export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
    go build -ldflags "-linkmode=external -X main.version=$pkgver" -o bin/gadak ./cmd/gadak
}

check() {
    cd "$pkgname-$pkgver"
    # Some tests locate sources by their build path, which -trimpath removes
    export GOFLAGS='-mod=readonly -modcacherw'
    # Flaky: expect two consecutive visits to get different millisecond timestamps
    go test -skip '^(TestRecordVisitMaintainsSessions|TestChangedSinceSeenJoin)$' ./...
    # served-identity needs a git checkout
    npm run test:unit -- --exclude e2e/served-identity.unit.ts
    npm test --prefix mobile
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 bin/gadak -t "$pkgdir/usr/bin"
    install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 README.md CHANGELOG.md SECURITY.md -t "$pkgdir/usr/share/doc/$pkgname"
}
