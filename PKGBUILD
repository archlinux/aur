# Maintainer: Kewl <xrjy@nygb.rh.bet(rot13)>

pkgname=lighthouse-ethereum
pkgver=9.0.0
_pkgname=lighthouse
pkgrel=1
pkgdesc='Ethereum consensus client in Rust'
arch=('x86_64' 'aarch64')
url='https://github.com/sigp/lighthouse'
license=('Apache-2.0')
# !lto: makepkg LTOFLAGS turn cc-rs static archives into GCC LTO objects, which lld cannot link.
options=('!lto')
conflicts=('lighthouse-ethereum-bin' 'lighthouse-bin')

depends=('glibc' 'libgcc' 'libstdc++' 'sqlite' 'zlib')
makedepends=('cargo' 'cmake' 'clang' 'lld' 'protobuf' 'make' 'git' 'pkgconf')
source=("git+https://github.com/sigp/lighthouse.git#tag=v$pkgver")
sha256sums=('653f3a20b8c5341a37b76bb07addbf745471a3d4bc8f54e7ed0c0edd9e332db6')

prepare() {
    cd "${srcdir}/${_pkgname}"
    sed -i 's/^rusqlite = { version = "0.41", features = \["bundled"\] }$/rusqlite = { version = "0.41" }/' Cargo.toml
    grep -Fxq 'rusqlite = { version = "0.41" }' Cargo.toml \
      || { echo 'prepare(): rusqlite unbundle failed' >&2; return 1; }
}

build() {
    cd "${srcdir}/${_pkgname}"

    export CARGO_INCREMENTAL=0
    export CARGO_HOME="${srcdir}/cargo-home"
    export CARGO_INSTALL_ROOT="${srcdir}/cargo-install"
    export CARGO_TARGET_DIR="${srcdir}/target"
    export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
    # portable: BLST portable; omit sysmalloc so default jemalloc is used (see lighthouse --version).
    export FEATURES=portable
    case "${CARCH}" in
        aarch64) export JEMALLOC_SYS_WITH_LG_PAGE=16 ;; # 64 KiB pages on some arm64 hosts
    esac

    # aws-lc-sys jitterentropy must be -O0; makepkg CFLAGS -O2 is appended by cc-rs and wins
    # (EnvGuard ineffective with cc 1.6 env cache). Skip that entropy source instead.
    export AWS_LC_SYS_NO_JITTER_ENTROPY=1

    PROFILE=maxperf make
}

package() {
    install -D -m755 "${srcdir}/cargo-install/bin/lighthouse" "${pkgdir}/usr/bin/lighthouse"
    install -D -m644 "${srcdir}/${_pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
}
