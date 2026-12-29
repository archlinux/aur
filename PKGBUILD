# Maintainer: Mark Karlinsky <mark.devnull@gmail.com>
pkgname=nss-docker-ng
pkgver=1.3.0
pkgrel=1
pkgdesc="NSS plugin for resolving Docker containers by ID or name"
arch=('x86_64')
url="https://github.com/petski/nss-docker-ng"
license=('MIT')
depends=(
    'glibc'
    'libgcc'
)
makedepends=(
    'git'
    'cargo'
    'patchelf'
)
optdepends=(
    'docker: local container engine daemon'
)
options=(!lto)
_tag=db8fdbc0d6ce21563f76b596dea3bc3d3d6f2f2a # git rev-parse "v$pkgver"
source=("git+${url}.git#tag=${_tag}")
sha256sums=('cb3274b2e41cb571d0339bd36cd2d5cdc12bc419553413d2846aa514909e381e')

prepare() {
    cd "$srcdir/$pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_HOME="$(pwd)/.cargo"
    cargo fetch --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$srcdir/$pkgname"
    export RUSTFLAGS="--remap-path-prefix=$srcdir=/"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_HOME="$(pwd)/.cargo"
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --all-features
    patchelf --set-soname libnss_docker_ng.so.2 target/release/libnss_docker_ng.so
}

package() {
    cd "$srcdir/$pkgname"
    install -Dm755 "target/release/libnss_docker_ng.so" "$pkgdir/usr/lib/libnss_docker_ng.so.2"
    ln -sf libnss_docker_ng.so.2 "$pkgdir/usr/lib/libnss_docker_ng.so"
    install -Dm644 "LICENSE"   -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 "README.md" -t "$pkgdir/usr/share/doc/$pkgname/"
}
