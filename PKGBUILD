# Maintainer: William Whittaker <william@mailliw.org>

pkgname=cargo-cntp-bundle-git
pkgver=0.4.1.r1.g026a8d7
pkgrel=1
epoch=1
pkgdesc="Bundle tool from the Contemporary project"
arch=(x86_64 aarch64)
url="https://github.com/vicr123/contemporary-rs"
license=(Apache-2.0)
groups=()
depends=(
         curl libcurl.so
         fontconfig
         desktop-file-utils
         openssl libcrypto.so libssl.so
         gcc-libs # libgcc_s.so libstdc++.so
         glibc # libc.so libm.so
         zlib libz.so
         zstd libzstd.so)
makedepends=(
             cargo
             cmake
             rust
             git)
options=(!debug)
source=("git+https://github.com/vicr123/contemporary-rs")
sha256sums=(SKIP)
provides=(cargo-cntp-bundle)
conflicts=(cargo-cntp-bundle)

prepare() {
	cd "$srcdir/contemporary-rs/deploy_tool/cargo_cntp_bundle"
	cargo fetch --locked
}

build() {
    cd "$srcdir/contemporary-rs/deploy_tool/cargo_cntp_bundle"
	CFLAGS+=' -ffat-lto-objects'
	CXXFLAGS+=' -ffat-lto-objects'
    cargo build --release --locked
}

package() {
    cd "$srcdir/contemporary-rs/"
    install -Dm755 target/release/cargo-cntp-bundle "${pkgdir}/usr/bin/cargo-cntp-bundle"
}

pkgver() {
    cd "$srcdir/contemporary-rs"
    ( set -o pipefail
      git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
      printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
    )
}
