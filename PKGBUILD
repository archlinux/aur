# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: MFW78 <mfw78@chasingseed.com>

pkgname=swarm-bee
pkgver=2.8.4
pkgrel=1
pkgdesc="Swarm network client implemented in Go"
arch=(x86_64 i686 armv7h aarch64)
url="https://github.com/ethersphere/bee"
license=(BSD-3-Clause)
depends=(bash)
optdepends=('swarm-bee-clef: external signer for bee')
makedepends=(go git)
backup=(etc/bee/bee.yaml)
install="$pkgname.install"
source=("$pkgname::git+$url#tag=v$pkgver"
        "$pkgname.sysusers"
        "$pkgname.tmpfiles")
sha256sums=('0532d8a7f6a098b25139739c12fc065e2c175cb1f18eca1f70f822b8a3205c16'
            'e38f838c087d7e1986775a64cf1c4293ce3234bb50f0e2366b9b8ce89faf8b2a'
            '4aab758b7e4702771f3fb2d4db11ac094cc9163f4a4cf9ecfd321530f9cfab2e')

prepare() {
    export GOPATH="$srcdir"
    cd "$pkgname"
    sed -i \
        -e '/LDFLAGS/s/?=/+=/' \
        -e '/CGO_ENABLED/s/0/1/' \
        Makefile
    go mod download -modcacherw
}

build() {
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
    cd "$pkgname"
    VERSION="$pkgver" LDFLAGS="-linkmode=external" make binary
    ./dist/bee completion bash > "$pkgname.bash"
    ./dist/bee completion zsh > "$pkgname.zsh"
    ./dist/bee completion fish > "$pkgname.fish"
}

check() {
    cd "$pkgname"
    make test
}

package() {
    cd "$pkgname"
    install -Dm755 dist/bee -t "$pkgdir/usr/bin/"
    install -Dm644 "$pkgname.bash" "$pkgdir/usr/share/bash-completion/completions/bee"
    install -Dm644 "$pkgname.zsh" "$pkgdir/usr/share/zsh/site-functions/_bee"
    install -Dm644 "$pkgname.fish" -t "$pkgdir/usr/share/fish/vendor_completions.d/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 packaging/default "$pkgdir/etc/default/bee"
    install -Dm644 packaging/bee.yaml -t "$pkgdir/etc/bee/"
    install -Dm644 packaging/bee.service -t "$pkgdir/usr/lib/systemd/system/"
    install -Dm755 packaging/bee-get-addr -t "$pkgdir/usr/bin/"
    install -Dm644 "$srcdir/$pkgname.sysusers" "$pkgdir/usr/lib/sysusers.d/$pkgname.conf"
    install -Dm644 "$srcdir/$pkgname.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/$pkgname.conf"
}
