# Maintainer: Rolv Apneseth <rolv.apneseth at gmail dot com>

_reponame=frankfurte-rs
_repo=https://github.com/Rolv-Apneseth/$_reponame
pkgname=frs
pkgver=0.0.7
pkgrel=1
pkgdesc='CLI wrapper around the Frankfurter API, used for getting the latest and historical currency exchange rates'
arch=('i686' 'x86_64' 'aarch64')
url=${_repo}
license=('MIT')
depends=('libgcc' 'glibc' 'openssl')
makedepends=('cargo')
provides=("$pkgname")
conflicts=("$pkgname")
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha512sums=('fbb0a8eba4ac3796886ea8327a8f0cc70568a0c200c36f098b690198434b56ef40b76bae5b85650ff9264510b937ad83bfc137bfdd9a12972d25caed31757212')
options=(!debug !lto)

prepare() {
    cd "$_reponame"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "$_reponame"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

package() {
    cd "$_reponame"
    install -Dm755 "target/release/$pkgname" \
        -t "$pkgdir/usr/bin"
    install -Dm644 LICEN?E \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
