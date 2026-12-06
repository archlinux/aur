# Maintainer: futpib-bot <futpib-bot@users.noreply.github.com>

pkgname=iroh-adb-git
pkgver=r1.8c0b527
pkgrel=1
pkgdesc='Keep Android ADB reachable through a persistent Iroh identity'
arch=('x86_64' 'aarch64')
url='https://github.com/futpib/iroh-adb'
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'android-tools' 'ca-certificates')
makedepends=('cargo' 'git')
optdepends=('systemd: run the companion continuously as a user service')
provides=('iroh-adb')
conflicts=('iroh-adb')
source=("iroh-adb::git+$url.git#branch=master")
sha256sums=('SKIP')

export RUSTUP_TOOLCHAIN=stable
export CARGO_TARGET_DIR=target

pkgver() {
    cd "$srcdir/iroh-adb" || return
    printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "$srcdir/iroh-adb" || return
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
    cd "$srcdir/iroh-adb" || return
    CFLAGS+=' -ffat-lto-objects'
    CXXFLAGS+=' -ffat-lto-objects'
    cargo build --frozen --release --bin iroh-adb
}

check() {
    cd "$srcdir/iroh-adb" || return
    cargo test --frozen --release --workspace
}

package() {
    cd "$srcdir/iroh-adb" || return
    install -Dm755 target/release/iroh-adb "$pkgdir/usr/bin/iroh-adb"
    sed -e 's|%h/.local/bin/iroh-adb|/usr/bin/iroh-adb|' \
        -e 's|^Environment=PATH=.*|Environment=PATH=/usr/bin|' \
        contrib/iroh-adb.service \
        | install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/iroh-adb.service"
    install -Dm755 scripts/setup-adb.sh "$pkgdir/usr/share/iroh-adb/setup-adb.sh"
    install -Dm644 README.md "$pkgdir/usr/share/doc/iroh-adb/README.md"
    install -Dm644 NOTICE "$pkgdir/usr/share/doc/iroh-adb/NOTICE"
}
