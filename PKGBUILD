# Maintainer: futpib-bot <futpib-bot@users.noreply.github.com>

pkgname=slopd-git
pkgver=r457.45315dd
pkgrel=1
pkgdesc="Claude agent session manager daemon"
arch=('x86_64')
url="https://github.com/futpib/slopd"
license=('custom')
depends=('tmux')
makedepends=('rust' 'cargo' 'git')
provides=('slopd' 'slopctl' 'slopd-mcp')
conflicts=('slopd')
source=("git+https://github.com/futpib/slopd.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/slopd"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "$srcdir/slopd"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$srcdir/slopd"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    CFLAGS+=" -ffat-lto-objects"
    CXXFLAGS+=" -ffat-lto-objects"
    cargo build --frozen --release --bin slopd --bin slopctl --bin slopd-mcp
}

package() {
    cd "$srcdir/slopd"
    # Main user-facing executables
    install -Dm755 -t "$pkgdir/usr/bin" target/release/{slopd,slopctl,slopd-mcp}
    # Install user systemd service with corrected ExecStart path
    sed 's|ExecStart=.*|ExecStart=/usr/bin/slopd|' slopd.service \
        | install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/slopd.service"
}
