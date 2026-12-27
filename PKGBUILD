# Maintainer: Iyán Méndez Veiga <me (at) iyanmv (dot) com>
pkgname=thorium
pkgver=1.8.1
pkgrel=2
pkgdesc="A highly scalable, distributed malware analysis and data generation framework"
arch=(x86_64)
url="https://cisagov.github.io/thorium/"
license=(LicenseRef-custom)
depends=(
    glibc
    libgcc
    openssl
    xz
    zlib
)
makedepends=(
    cargo-nightly
    git
)
source=(
    $pkgname::git+https://github.com/cisagov/thorium.git#tag=$pkgver
    swagger-ui-5.17.14.zip::https://github.com/swagger-api/swagger-ui/archive/refs/tags/v5.17.14.zip
)
b2sums=(
    '71842e8efa776304512f4e9fe6cc2264eaff45e9b34c0017022e4f0fab4b7ab284a14589ab046a56595b671dcdd718cd81869e875ae08cbc3541ab21f03f5567'
    'a7ae0b0a89676ab5fd2f945ec0a1b888a43e23e4093cadb4e7c825826a7424c90ce8eaa70ba0a67e3fb95dc2aa5e81668a4d4e25943370cc939dfe8ede730b03')
options=(!lto)

prepare() {
    cd $pkgname
    export RUSTUP_TOOLCHAIN=nightly
    export OPENSSL_NO_VENDOR=1
    cargo fetch --locked --target host-tuple
}

build() {
    cd $pkgname
    export RUSTUP_TOOLCHAIN=nightly
    export CARGO_TARGET_DIR=target
    export OPENSSL_NO_VENDOR=1
    export RUSTFLAGS="$RUSTFLAGS -C target-feature=+aes,+sse2"
    export SWAGGER_UI_DOWNLOAD_URL="file://$srcdir/swagger-ui-5.17.14.zip"
    cargo build --frozen --release
}

# TODO: run tests when they are fixed
# See: https://github.com/cisagov/thorium/issues/26
# check() {
#    cd $pkgname
#    export RUSTUP_TOOLCHAIN=nightly
#    export OPENSSL_NO_VENDOR=1
#    export RUSTFLAGS="$RUSTFLAGS -C target-feature=+aes,+sse2"
#    cargo test --frozen
# }

package() {
    cd $pkgname/target/release
    install -Dm0755 -t "$pkgdir"/usr/bin/ thoradm
    install -Dm0755 -t "$pkgdir"/usr/bin/ thorctl
    install -Dm0755 -t "$pkgdir"/usr/bin/ thorium-agent
    install -Dm0755 -t "$pkgdir"/usr/bin/ thorium-api
    install -Dm0755 -t "$pkgdir"/usr/bin/ thorium-event-handler
    install -Dm0755 -t "$pkgdir"/usr/bin/ thorium-operator
    install -Dm0755 -t "$pkgdir"/usr/bin/ thorium-reactor
    install -Dm0755 -t "$pkgdir"/usr/bin/ thorium-scaler
    install -Dm0755 -t "$pkgdir"/usr/bin/ thorium-search-streamer
    install -Dm644 "$srcdir"/$pkgname/LICENSE "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}
