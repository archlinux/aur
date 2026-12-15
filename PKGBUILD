# Maintainer: futpib-bot <futpib-bot@users.noreply.github.com>

pkgname=cache-clean-git
pkgver=r2.73f386e
pkgrel=2
pkgdesc='Bounded-memory cleanup of reproducible caches and build artifacts, including full disks'
arch=('x86_64')
url='https://github.com/futpib/cache-clean'
license=('GPL-3.0-only')
# Git resolves index paths; coreutils supplies rm for system-cache cleanup.
depends=('coreutils' 'git' 'glibc' 'libgcc')
makedepends=('cargo')
checkdepends=('python')
optdepends=(
    'docker: optional Docker cache, image and network cleanup'
    'docker-buildx: inspect local BuildKit builders for pressure cleanup'
    'sudo: optional cleanup of root-owned package caches and journals'
    'systemd: scheduled cleanup with a user timer and optional journal cleanup'
)
provides=('cache-clean')
conflicts=('cache-clean')
source=("cache-clean::git+$url.git#branch=master" 'README.arch')
sha256sums=('SKIP' 'd0d2d3961ac63b65b61f0ea0aeb0571ca5d3b31d1faea118a6282902ec3fed8e')

export RUSTUP_TOOLCHAIN=stable
export CARGO_TARGET_DIR=target

pkgver() {
    cd "$srcdir/cache-clean" || return
    printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "$srcdir/cache-clean" || return
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
    cd "$srcdir/cache-clean" || return
    cargo build --frozen --release --bin cache-clean
}

check() {
    cd "$srcdir/cache-clean" || return
    python tests/e2e.py target/release/cache-clean
}

package() {
    cd "$srcdir/cache-clean" || return
    install -Dm755 target/release/cache-clean "$pkgdir/usr/bin/cache-clean"
    sed 's|%h/.local/libexec/cache-clean|/usr/bin/cache-clean|' systemd/cache-clean.service \
        | install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/cache-clean.service"
    install -Dm644 systemd/cache-clean.timer "$pkgdir/usr/lib/systemd/user/cache-clean.timer"
    install -Dm644 -t "$pkgdir/usr/share/doc/cache-clean" README.md "$srcdir/README.arch"
    install -Dm644 config/cache-clean.conf "$pkgdir/usr/share/doc/cache-clean/cache-clean.conf"
}
