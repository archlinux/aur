pkgname=iroh-c-ffi
pkgver=0.101.0.r10.g83d2f9d
pkgrel=1
# Pinned to the commit that moves to iroh 1.7; no upstream tag includes it yet.
_commit=83d2f9da4fd23821c7d324d63513bdb1cfc0ac2b
pkgdesc='C library and header for iroh, p2p QUIC connections dialed by public key'
arch=(x86_64 aarch64)
url='https://github.com/n0-computer/iroh-c-ffi'
license=('MIT OR Apache-2.0')
depends=(glibc libgcc_s.so)
makedepends=(cargo)
provides=(libiroh_c_ffi.so)
options=(!lto)
source=("$pkgname-$pkgver.tar.gz::$url/archive/$_commit.tar.gz")
b2sums=('5e12cb7ff3db6fb7ab809b490c49caf5815b1db93c2e4cdced2ae676e7c3e56e80a370e6fc2dba650045b86595328819536526fbe881390164ca0d4edd598e13')

prepare() {
    cd "$pkgname-$_commit"

    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's|host: ||p')"
}

build() {
    cd "$pkgname-$_commit"

    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    # Cargo does not set a soname for cdylibs, so pass one to the linker.
    cargo rustc --frozen --release --lib --crate-type cdylib -- \
        -C link-arg=-Wl,-soname,libiroh_c_ffi.so
}

package() {
    cd "$pkgname-$_commit"

    install -Dm0755 -t "$pkgdir/usr/lib/" target/release/libiroh_c_ffi.so
    install -Dm0644 -t "$pkgdir/usr/include/" irohnet.h
    install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE-MIT
}
