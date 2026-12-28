# Maintainer: willow <willow@purring.fyi>

_pkgname=foreman
pkgname=foreman-git
pkgver=1.7.3.r0.g658424f
pkgrel=2
pkgdesc='Toolchain manager for Roblox projects'
arch=('aarch64' 'i686' 'x86_64')
url='https://github.com/Roblox/foreman'
license=('MIT')
depends=('bzip2' 'glibc' 'libgcc' 'openssl-3')
makedepends=('cargo' 'git')
provides=("${_pkgname}=${pkgver}")
conflicts=($_pkgname)
source=("${_pkgname}::git+${url}")
md5sums=('SKIP')

pkgver() {
    cd $_pkgname
    git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
    export RUSTUP_TOOLCHAIN=stable

    cd $_pkgname
    cargo fetch --locked --target host-tuple
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export OPENSSL_NO_VENDOR=1
    export OPENSSL_LIB_DIR=/usr/lib/openssl-3
    export OPENSSL_INCLUDE_DIR=/usr/include/openssl-3

    cd $_pkgname
    cargo build --frozen --release
}

check() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export OPENSSL_NO_VENDOR=1
    export OPENSSL_LIB_DIR=/usr/lib/openssl-3
    export OPENSSL_INCLUDE_DIR=/usr/include/openssl-3

    cd $_pkgname
    cargo test --frozen -- \
        --skip snapshot_install_all_tools_before_failing
}

package() {
    cd $_pkgname
    install -Dm755 -t "${pkgdir}/usr/bin" "target/release/${_pkgname}"
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${_pkgname}" LICENSE.txt
}
