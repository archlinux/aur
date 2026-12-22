# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=influxdb3
pkgver=3.12.4
_commit=4f12e593bd7f24a2df517a0cf32b126919934581
pkgrel=1
pkgdesc='Scalable datastore for metrics, events, and real-time analytics'
arch=('x86_64')
url='https://www.influxdata.com/products/influxdb3/'
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc' 'python')
makedepends=('cargo' 'protobuf')
source=(
    "$pkgname-$pkgver.tar.gz::https://github.com/influxdata/influxdb/archive/refs/tags/v$pkgver.tar.gz"
    'influxdb3.sysusers'
    'influxdb3.tmpfiles'
)
b2sums=(
    '6cd9a8319497851788dceb779756279f53c784ff8c1b31832b6691aa2e3a94cc92b08e027c6440ab6a6259c560ae9fb9f47d86753ce57bd0aba1985c9e2621aa'
    '1f119aaed81914fcb75098dde95f894c52b11d825eb5a9bca21848a88c1e85d1dc5e6044aeb14465d9e0cec294ac9b15b505cdf275a31e439ac53044e0f651aa'
    'c00c44696c9ff81d2c9b840d434c3bdbdd5c8265ec75b2697e6414c648c075e61708cbab7ce988421b6eacbf6f6bcb5496713b952121aa22c691a48874e03dd2'
)
backup=('etc/influxdb3/influxdb3-core.conf')
options=('!lto')

prepare() {
    cd "influxdb-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
    cd "influxdb-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export GIT_HASH=$_commit
    cargo build --frozen --release --all-features
}

check() {
    cd "influxdb-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export GIT_HASH=$_commit
    cargo test --frozen --all-features
}

package() {
    install -Dm644 influxdb3.sysusers "$pkgdir/usr/lib/sysusers.d/$pkgname.conf"
    install -Dm644 influxdb3.tmpfiles "$pkgdir/usr/lib/tmpfiles.d/$pkgname.conf"

    cd "influxdb-$pkgver"
    local _fsdir=.circleci/packages/influxdb3/fs
    install -Dm644 LICENSE-APACHE LICENSE-MIT -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 README.md README_processing_engine.md -t "$pkgdir/usr/share/doc/$pkgname"
    install -Dm644 "$_fsdir/lib/systemd/system/influxdb3-core.service" -t "$pkgdir/usr/lib/systemd/system"
    sed -i \
        -e 's|^ExecStart=/usr/lib/influxdb3/python/bin/python3|ExecStart=/usr/bin/python3|' \
        -e 's|^Type=simple|Type=exec|' \
        "$pkgdir/usr/lib/systemd/system/influxdb3-core.service"
    install -Dm644 "$_fsdir/usr/share/influxdb3/influxdb3-core.conf" -t "$pkgdir/etc/$pkgname"
    install -Dm644 "$_fsdir/usr/lib/influxdb3/influxdb3-launcher" -t "$pkgdir/usr/lib/$pkgname"
    install -Dm755 "target/release/$pkgname" -t "$pkgdir/usr/bin"
}
