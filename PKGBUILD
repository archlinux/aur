pkgname=uu-linux-hybrid
pkgver=20261219.1
pkgrel=1
pkgdesc='Unofficial Linux client for NetEase UU using Rust and Wine'
arch=(x86_64)
url='https://github.com/Scarecrow928/uu-linux-hybrid'
license=(MIT)
options=(!debug !lto)
depends=(bash sudo shadow glibc libgcc systemd wine libpcap 7zip bind ca-certificates curl iproute2 nftables openssl slirp4netns util-linux)
source=("uu-linux-hybrid-20261219.1.tar.gz::$url/archive/refs/tags/v20261219.1.tar.gz")
sha256sums=('31e28ee3b4fb630bc6ef9b7736874446abbcfab2e096495584f70b745058dc06')
makedepends=(rust mingw-w64-gcc nodejs npm perl)

prepare() {
    cd "$srcdir/$pkgname-$pkgver"
    npm --prefix web ci --registry=https://registry.npmmirror.com --no-audit --no-fund
}

build() {
    cd "$srcdir/$pkgname-$pkgver"
    OPENSSL_NO_VENDOR=1 UU_RELEASE_VERSION="$pkgver" make build
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    make PREFIX=/usr DESTDIR="$pkgdir" install
    install -Dm755 packaging/native-remove "$pkgdir/usr/libexec/uu-linux-hybrid-remove"
    install -Dm644 packaging/arch/uu-linux-hybrid.hook "$pkgdir/usr/share/libalpm/hooks/00-uu-linux-hybrid.hook"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
